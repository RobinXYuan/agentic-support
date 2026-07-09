import json
import os
from typing import AsyncIterator

from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import InMemorySaver

from app.config import (
    AGENT_CONFIG_PATH,
    DEEPSEEK_API_KEY,
    DEEPSEEK_BASE_URL,
    DEEPSEEK_MODEL,
)
from app.models.chat import ChatEvent
from app.tools import (
    HandoffToHumanTool,
    QueryOrderTool,
    QueryTicketTool,
    SearchKnowledgeBaseTool,
)


class AgentService:
    def __init__(self):
        self._checkpointer = InMemorySaver()
        self._tools = [
            SearchKnowledgeBaseTool(),
            QueryOrderTool(),
            QueryTicketTool(),
            HandoffToHumanTool(),
        ]

    def _create_llm(self) -> ChatOpenAI:
        return ChatOpenAI(
            model=DEEPSEEK_MODEL,
            api_key=DEEPSEEK_API_KEY,
            base_url=DEEPSEEK_BASE_URL,
            streaming=True,
            temperature=0.3,
        )

    def _load_config(self) -> dict:
        if not os.path.exists(AGENT_CONFIG_PATH):
            return self._default_config()
        try:
            with open(AGENT_CONFIG_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return self._default_config()

    def _default_config(self) -> dict:
        return {
            "system_prompt": "你是一位专业、友好的 TeamFlow 客服助手。",
            "persona": "耐心细致，善于倾听",
            "tone": "友好亲切，保持专业",
            "handoff_threshold": "",
        }

    def _build_system_prompt(self, config: dict) -> str:
        prompt = config.get("system_prompt", "")
        prompt = prompt.replace("{{persona}}", config.get("persona", ""))
        prompt = prompt.replace("{{tone}}", config.get("tone", ""))
        prompt = prompt.replace("{{handoff_threshold}}", config.get("handoff_threshold", ""))
        return prompt

    def _build_agent(self):
        config = self._load_config()
        system_prompt = self._build_system_prompt(config)

        return create_agent(
            model=self._create_llm(),
            tools=self._tools,
            system_prompt=system_prompt,
            checkpointer=self._checkpointer,
        )

    async def stream_chat(self, session_id: str, message: str) -> AsyncIterator[str]:
        run_config = {"configurable": {"thread_id": session_id}}

        try:
            agent = self._build_agent()
            async for event in agent.astream_events(
                {"messages": [HumanMessage(content=message)]},
                config=run_config,
                version="v2",
            ):
                kind = event.get("event")

                if kind == "on_chat_model_stream":
                    chunk = event.get("data", {}).get("chunk")
                    if chunk:
                        content = chunk.content if hasattr(chunk, "content") else ""
                        if content and isinstance(content, str) and content.strip():
                            yield ChatEvent(
                                type="token", content=content
                            ).model_dump_json()

                elif kind == "on_tool_start":
                    tool_name = event.get("name", "")
                    yield ChatEvent(
                        type="tool_start",
                        content=f"正在查询：{tool_name}",
                        tool_name=tool_name,
                    ).model_dump_json()

                elif kind == "on_tool_end":
                    tool_name = event.get("name", "")
                    output = event.get("data", {}).get("output", "")
                    if tool_name == "handoff_to_human":
                        yield ChatEvent(
                            type="handoff",
                            content=str(output),
                        ).model_dump_json()
                    else:
                        yield ChatEvent(
                            type="tool_end",
                            content="查询完成",
                            tool_name=tool_name,
                        ).model_dump_json()

            yield ChatEvent(type="done").model_dump_json()

        except Exception:
            yield ChatEvent(
                type="error",
                content="抱歉，处理您的请求时出现错误，请稍后重试。",
            ).model_dump_json()
            yield ChatEvent(type="done").model_dump_json()


agent_service = AgentService()
