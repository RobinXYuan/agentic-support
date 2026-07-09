from typing import Literal

from pydantic import BaseModel


class ChatRequest(BaseModel):
    message: str
    session_id: str


class ChatEvent(BaseModel):
    type: Literal["token", "tool_start", "tool_end", "handoff", "done", "error"]
    content: str | None = None
    tool_name: str | None = None
