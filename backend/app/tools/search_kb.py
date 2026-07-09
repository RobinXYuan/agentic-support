from langchain.tools import BaseTool
from pydantic import BaseModel, Field

from app.services.kb_service import KBService


class SearchKBInput(BaseModel):
    query: str = Field(description="The user's question to search the knowledge base for")


class SearchKnowledgeBaseTool(BaseTool):
    name: str = "search_knowledge_base"
    description: str = (
        "Search the TeamFlow knowledge base for answers to user questions. "
        "Use this tool when the user asks about product features, how-tos, pricing, "
        "account management, or any FAQ topics. Input should be the user's question "
        "as a natural language query."
    )
    args_schema: type[BaseModel] = SearchKBInput

    kb_service: KBService = Field(default_factory=KBService)

    def _run(self, query: str) -> str:
        results = self.kb_service.search(query, top_k=3)
        if not results:
            return "No relevant knowledge base entries found."

        parts: list[str] = []
        for i, entry in enumerate(results, 1):
            parts.append(f"[{i}] {entry.title}\n{entry.content}\n")

        return "\n".join(parts).strip()
