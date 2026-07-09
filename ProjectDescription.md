# Agentic Support Proejct Description

## 1. Project Background & Strategic Objectives

### 1.1 Business Context
This project simulates a B2B SaaS startup named **「TeamFlow」** — a lightweight team collaboration tool (a minimalist hybrid of Slack + Notion). The company serves approximately 2,000 SMB customers.

With user growth, the human support team (5 agents) currently handles ~300 tickets daily, of which **70% are repetitive FAQs** (e.g., "How to invite members?", "Where can I download my invoice?"). This overload causes delayed response times for high-value customers with complex technical issues. The leadership has mandated a **50% improvement in support response speed** without expanding headcount.

### 1.2 Product Objective
This project is a **technology prototype (MVP)** for the "TeamFlow AI Support Agent," designed to validate three core hypotheses:

- Can an AI Agent independently resolve **common issues** and reduce human intervention rates to below 30%?
- Through **Tool Calling**, can the Agent query backend data (e.g., order status) just like a human support rep?
- When encountering sensitive operations (e.g., project deletion, refunds), can the Agent **gracefully hand off control** to a human?

### 1.3 Target Users & Use Cases

- **Primary Users**: TeamFlow registered users (both admins and regular members) with varying technical backgrounds.
- **Core Scenarios**:
  1. Feature guidance (e.g., "How do I export project data?")
  2. Lightweight transactional queries (e.g., "Check the status of order ORD-123")
  3. Sentiment handling & ticket routing (when users express frustration or request refunds)

### 1.4 Design Principle: Safety-First
> *"While we aim for the AI to resolve 70% of inquiries, for any operation involving money or data, **we prefer false positives (escalating unnecessarily) over false negatives (the AI performing unauthorized actions).** "*

This principle drives the agent's conservative tool-calling behavior and low escalation threshold — reflecting a **Responsible AI** engineering mindset.

### 1.5 MVP Functionalities & Constraints

1. Chat interface

Build a web-based chat UI where a user can talk to the AI agent. It should feel like a real conversation, not a form.

- **Analytics or logging** — Show conversation logs, topic tracking, or basic metrics.
- **Streaming responses** — The agent's replies appear incrementally, like ChatGPT.

2. Admin / config view

A simple page where a "business owner" can view or edit the agent's instructions, knowledge base, or behavior.

3. Knowledge base

The agent should answer questions based on a knowledge base you create (FAQ, product info, policies, etc.). This can be as simple as a set of text documents or structured data — the key is that the agent retrieves and uses this information rather than purely relying on the LLM's general knowledge.

4. Agent personality and instructions

The agent should have a clear persona, tone, and behavior guidelines. It should know what it can and cannot do.

- **Tool calling** — The agent can perform actions: look up an order, check availability, create a ticket, calculate shipping, etc. Even with mock data, this shows agentic capability.
- **Conversation memory** — The agent remembers context within a session (and optionally across sessions).
- **Multi-turn reasoning** — The agent asks clarifying questions before taking action.
- **Handoff logic** — The agent detects when to escalate and provides a smooth transition.
- **Support Models** — Deepseek

5. Graceful boundaries

The agent should handle situations where it cannot answer — for example, by offering to connect the user with a human agent, or by acknowledging its limitations.
