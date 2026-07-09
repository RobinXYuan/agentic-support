from pydantic import BaseModel


class AgentConfig(BaseModel):
    system_prompt: str
    persona: str
    tone: str
    handoff_threshold: str


class KBItem(BaseModel):
    id: str
    title: str
    content: str
    tags: list[str] = []
