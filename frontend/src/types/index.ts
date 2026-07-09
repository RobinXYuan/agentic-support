export interface ChatRequest {
  message: string;
  session_id: string;
}

export interface ChatEvent {
  type: "token" | "tool_start" | "tool_end" | "handoff" | "done" | "error";
  content?: string;
  tool_name?: string;
}

export interface Message {
  id: string;
  role: "user" | "agent";
  content: string;
  toolCalls?: ToolCall[];
}

export interface ToolCall {
  name: string;
  input?: Record<string, unknown>;
  output?: string;
  status: "running" | "done" | "error";
}

export interface AgentConfig {
  system_prompt: string;
  persona: string;
  tone: string;
  handoff_threshold: string;
}

export interface KBItem {
  id: string;
  title: string;
  content: string;
  tags: string[];
}
