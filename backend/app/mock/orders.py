from datetime import datetime, timedelta
from typing import Optional

MOCK_ORDERS: list[dict] = [
    {
        "order_id": "ORD-20240001",
        "customer_name": "张三",
        "email": "zhangsan@example.com",
        "plan": "Pro",
        "plan_type": "monthly",
        "amount": 199.00,
        "currency": "CNY",
        "status": "active",
        "started_at": "2024-01-15",
        "next_billing_at": (datetime.now() + timedelta(days=15)).strftime("%Y-%m-%d"),
    },
    {
        "order_id": "ORD-20240002",
        "customer_name": "李四",
        "email": "lisi@example.com",
        "plan": "Enterprise",
        "plan_type": "annual",
        "amount": 1999.00,
        "currency": "CNY",
        "status": "active",
        "started_at": "2024-03-01",
        "next_billing_at": "2025-03-01",
    },
    {
        "order_id": "ORD-20240003",
        "customer_name": "王五",
        "email": "wangwu@example.com",
        "plan": "Free",
        "plan_type": "forever",
        "amount": 0.00,
        "currency": "CNY",
        "status": "active",
        "started_at": "2024-06-01",
        "next_billing_at": None,
    },
    {
        "order_id": "ORD-20240004",
        "customer_name": "赵六",
        "email": "zhaoliu@example.com",
        "plan": "Pro",
        "plan_type": "monthly",
        "amount": 199.00,
        "currency": "CNY",
        "status": "past_due",
        "started_at": "2024-04-01",
        "next_billing_at": (datetime.now() - timedelta(days=3)).strftime("%Y-%m-%d"),
    },
    {
        "order_id": "ORD-20240005",
        "customer_name": "孙七",
        "email": "sunqi@example.com",
        "plan": "Enterprise",
        "plan_type": "annual",
        "amount": 3999.00,
        "currency": "CNY",
        "status": "cancelled",
        "started_at": "2024-01-01",
        "next_billing_at": None,
    },
    {
        "order_id": "ORD-20240006",
        "customer_name": "周八",
        "email": "zhouba@example.com",
        "plan": "Pro",
        "plan_type": "monthly",
        "amount": 199.00,
        "currency": "CNY",
        "status": "active",
        "started_at": "2024-07-01",
        "next_billing_at": (datetime.now() + timedelta(days=20)).strftime("%Y-%m-%d"),
    },
]


def find_order(order_id: str | None = None, email: str | None = None) -> Optional[dict]:
    for order in MOCK_ORDERS:
        if order_id and order["order_id"].lower() == order_id.lower():
            return order
        if email and order["email"].lower() == email.lower():
            return order
    return None


def search_orders(email: str) -> list[dict]:
    email_lower = email.lower()
    return [o for o in MOCK_ORDERS if o["email"].lower() == email_lower]
