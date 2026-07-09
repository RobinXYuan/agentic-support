from langchain.tools import BaseTool
from pydantic import BaseModel, Field

from app.mock.orders import find_order, search_orders


class QueryOrderInput(BaseModel):
    order_id: str | None = Field(default=None, description="The order ID (e.g. ORD-20240001)")
    email: str | None = Field(default=None, description="The customer email to look up orders by")


class QueryOrderTool(BaseTool):
    name: str = "query_order_status"
    description: str = (
        "Query a customer's order status by order ID or email address. "
        "Use this tool when the user asks about their subscription, billing, plan details, "
        "or order status. Provide either an order ID or the customer's email address."
    )
    args_schema: type[BaseModel] = QueryOrderInput

    def _run(self, order_id: str | None = None, email: str | None = None) -> str:
        if not order_id and not email:
            return "Please provide either an order_id or email to look up."

        if order_id:
            order = find_order(order_id=order_id)
            if not order:
                return f"No order found with ID '{order_id}'."

            status_labels = {
                "active": "生效中",
                "past_due": "已过期",
                "cancelled": "已取消",
            }

            return (
                f"订单号：{order['order_id']}\n"
                f"客户：{order['customer_name']} ({order['email']})\n"
                f"套餐：{order['plan']}（{order['plan_type']}）\n"
                f"金额：{order['currency']} {order['amount']:.2f}\n"
                f"状态：{status_labels.get(order['status'], order['status'])}\n"
                f"开通时间：{order['started_at']}\n"
                f"下次续费：{order['next_billing_at'] or '不适用'}"
            )

        if email:
            orders = search_orders(email)
            if not orders:
                return f"No orders found for email '{email}'."

            lines: list[str] = []
            for o in orders:
                lines.append(
                    f"- {o['order_id']}: {o['plan']}（{o['plan_type']}），"
                    f"金额 {o['currency']} {o['amount']:.2f}，状态 {o['status']}"
                )
            return f"找到 {len(orders)} 个订单：\n" + "\n".join(lines)

        return "No results found."
