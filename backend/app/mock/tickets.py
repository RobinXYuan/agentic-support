from datetime import datetime, timedelta
from typing import Optional

MOCK_TICKETS: list[dict] = [
    {
        "ticket_id": "TKT-20240001",
        "subject": "无法导出项目报告",
        "description": "在项目详情页点击「导出报告」按钮后无响应，已尝试更换浏览器和清理缓存均无效。",
        "customer_name": "张三",
        "email": "zhangsan@example.com",
        "status": "in_progress",
        "priority": "high",
        "created_at": "2024-07-05",
        "updated_at": "2024-07-08",
        "assignee": "客服小王",
    },
    {
        "ticket_id": "TKT-20240002",
        "subject": "Slack 集成无法正常接收通知",
        "description": "已按照文档完成 Slack 集成配置，但项目任务更新后 Slack 频道收不到通知。",
        "customer_name": "李四",
        "email": "lisi@example.com",
        "status": "open",
        "priority": "medium",
        "created_at": "2024-07-08",
        "updated_at": "2024-07-08",
        "assignee": None,
    },
    {
        "ticket_id": "TKT-20240003",
        "subject": "团队成员无法登录系统",
        "description": "新邀请的 3 位成员均反馈点击邀请链接后提示「链接已过期」，但邀请邮件是昨天刚发送的。",
        "customer_name": "王五",
        "email": "wangwu@example.com",
        "status": "resolved",
        "priority": "urgent",
        "created_at": "2024-07-01",
        "updated_at": "2024-07-02",
        "assignee": "客服小张",
    },
    {
        "ticket_id": "TKT-20240004",
        "subject": "询问发票开具流程",
        "description": "已升级至 Enterprise 计划，需要开具增值税专用发票，请问需要提供哪些材料？",
        "customer_name": "赵六",
        "email": "zhaoliu@example.com",
        "status": "open",
        "priority": "low",
        "created_at": "2024-07-09",
        "updated_at": "2024-07-09",
        "assignee": None,
    },
    {
        "ticket_id": "TKT-20240005",
        "subject": "数据看板加载缓慢",
        "description": "项目数据看板页面打开需要 30 秒以上，图表渲染后交互也十分卡顿，影响日常工作。",
        "customer_name": "孙七",
        "email": "sunqi@example.com",
        "status": "in_progress",
        "priority": "medium",
        "created_at": "2024-07-06",
        "updated_at": "2024-07-07",
        "assignee": "客服小李",
    },
    {
        "ticket_id": "TKT-20240006",
        "subject": "申请退款 - Pro 年费计划",
        "description": "购买后发现产品功能不满足团队需求，希望申请全额退款。购买时间为 2024-07-01。",
        "customer_name": "周八",
        "email": "zhouba@example.com",
        "status": "open",
        "priority": "high",
        "created_at": "2024-07-09",
        "updated_at": "2024-07-09",
        "assignee": None,
    },
]


def find_ticket(ticket_id: str) -> Optional[dict]:
    for ticket in MOCK_TICKETS:
        if ticket["ticket_id"].lower() == ticket_id.lower():
            return ticket
    return None


def search_tickets(email: str) -> list[dict]:
    email_lower = email.lower()
    return [t for t in MOCK_TICKETS if t["email"].lower() == email_lower]
