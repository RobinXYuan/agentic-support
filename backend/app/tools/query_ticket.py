from langchain.tools import BaseTool
from pydantic import BaseModel, Field

from app.mock.tickets import find_ticket, search_tickets


class QueryTicketInput(BaseModel):
    ticket_id: str | None = Field(default=None, description="The ticket ID (e.g. TKT-20240001)")
    email: str | None = Field(default=None, description="The customer email to look up tickets by")


class QueryTicketTool(BaseTool):
    name: str = "query_ticket_status"
    description: str = (
        "Query a support ticket's status by ticket ID or customer email. "
        "Use this tool when the user asks about a support ticket they've submitted, "
        "its progress, or resolution status. Provide either a ticket ID or the customer's email."
    )
    args_schema: type[BaseModel] = QueryTicketInput

    def _run(self, ticket_id: str | None = None, email: str | None = None) -> str:
        if not ticket_id and not email:
            return "Please provide either a ticket_id or email to look up."

        status_labels = {
            "open": "待处理",
            "in_progress": "处理中",
            "resolved": "已解决",
            "closed": "已关闭",
        }

        priority_labels = {
            "low": "低",
            "medium": "中",
            "high": "高",
            "urgent": "紧急",
        }

        if ticket_id:
            ticket = find_ticket(ticket_id)
            if not ticket:
                return f"No ticket found with ID '{ticket_id}'."

            return (
                f"工单号：{ticket['ticket_id']}\n"
                f"标题：{ticket['subject']}\n"
                f"描述：{ticket['description']}\n"
                f"客户：{ticket['customer_name']} ({ticket['email']})\n"
                f"状态：{status_labels.get(ticket['status'], ticket['status'])}\n"
                f"优先级：{priority_labels.get(ticket['priority'], ticket['priority'])}\n"
                f"处理人：{ticket['assignee'] or '待分配'}\n"
                f"创建时间：{ticket['created_at']}\n"
                f"更新时间：{ticket['updated_at']}"
            )

        if email:
            tickets = search_tickets(email)
            if not tickets:
                return f"No tickets found for email '{email}'."

            lines: list[str] = []
            for t in tickets:
                lines.append(
                    f"- {t['ticket_id']}: {t['subject']} "
                    f"（{status_labels.get(t['status'], t['status'])}，"
                    f"优先级 {priority_labels.get(t['priority'], t['priority'])}）"
                )
            return f"找到 {len(tickets)} 个工单：\n" + "\n".join(lines)

        return "No results found."
