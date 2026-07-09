import uuid
from datetime import datetime

from langchain.tools import BaseTool
from pydantic import BaseModel, Field


class HandoffInput(BaseModel):
    reason: str = Field(
        description="The reason for handing off to a human agent. "
        "Include a summary of what the user needs and why the AI cannot handle it."
    )
    user_issue: str = Field(
        default="",
        description="A brief summary of the user's original issue or request.",
    )
    user_email: str | None = Field(
        default=None,
        description="The user's email address if available, for the support team to follow up.",
    )


class HandoffToHumanTool(BaseTool):
    name: str = "handoff_to_human"
    description: str = (
        "Transfer the conversation to a human customer support agent and create a support ticket. "
        "Use this tool when: (1) the user explicitly requests to speak to a human, "
        "(2) the user's request involves refunds, deletions, or sensitive operations the AI cannot perform, "
        "(3) the user is extremely dissatisfied and wants to escalate. "
        "Always explain to the user that you are transferring them before calling this tool."
    )
    args_schema: type[BaseModel] = HandoffInput

    def _run(self, reason: str, user_issue: str = "", user_email: str | None = None) -> str:
        ticket_id = f"HD-{datetime.now().strftime('%Y%m%d')}-{uuid.uuid4().hex[:6].upper()}"

        lines = [
            f"已为您创建人工客服转接工单：{ticket_id}",
            "",
            f"转接原因：{reason}",
        ]
        if user_issue:
            lines.append(f"用户问题：{user_issue}")
        if user_email:
            lines.append(f"联系邮箱：{user_email}")

        lines.extend([
            "",
            "我们的客服团队将在工作时间内尽快与您联系，请耐心等待。",
            "如有紧急问题，您也可以拨打客服热线：400-888-TEAM。",
        ])

        return "\n".join(lines)
