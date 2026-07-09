import { useCallback, useRef, useState } from "react";
import type { Message, ToolCall } from "../types";
import { streamChat } from "../services/api";

function generateId(): string {
  return crypto.randomUUID();
}

export function useChat() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [isStreaming, setIsStreaming] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const sessionIdRef = useRef(generateId());

  const sendMessage = useCallback(async (text: string) => {
    const userMsg: Message = {
      id: generateId(),
      role: "user",
      content: text,
    };
    const agentMsg: Message = {
      id: generateId(),
      role: "agent",
      content: "",
    };

    setMessages((prev) => [...prev, userMsg, agentMsg]);
    setIsStreaming(true);
    setError(null);

    const addRunningToolCall = (msgId: string, tc: ToolCall) => {
      setMessages((prev) =>
        prev.map((m) => {
          if (m.id !== msgId) return m;
          return {
            ...m,
            toolCalls: [...(m.toolCalls || []), tc],
          };
        }),
      );
    };

    const finishRunningToolCall = (msgId: string, toolName: string, output?: string) => {
      setMessages((prev) =>
        prev.map((m) => {
          if (m.id !== msgId) return m;
          const toolCalls = (m.toolCalls || []).map((tc) =>
            tc.name === toolName && tc.status === "running"
              ? { ...tc, status: "done" as const, output }
              : tc,
          );
          return { ...m, toolCalls };
        }),
      );
    };

    try {
      for await (const event of streamChat({
        message: text,
        session_id: sessionIdRef.current,
      })) {
        switch (event.type) {
          case "token":
            setMessages((prev) =>
              prev.map((m) =>
                m.id === agentMsg.id
                  ? { ...m, content: m.content + (event.content || "") }
                  : m,
              ),
            );
            break;

          case "tool_start":
            addRunningToolCall(agentMsg.id, {
              name: event.tool_name || "unknown",
              status: "running",
            });
            break;

          case "tool_end":
            finishRunningToolCall(
              agentMsg.id,
              event.tool_name || "unknown",
              event.content,
            );
            break;

          case "handoff":
            setMessages((prev) =>
              prev.map((m) =>
                m.id === agentMsg.id
                  ? { ...m, content: m.content + (event.content || "") }
                  : m,
              ),
            );
            break;

          case "error":
            setMessages((prev) =>
              prev.map((m) =>
                m.id === agentMsg.id
                  ? { ...m, content: event.content || "An error occurred" }
                  : m,
              ),
            );
            break;

          case "done":
            break;
        }
      }
    } catch (e) {
      setError(String(e));
      setMessages((prev) =>
        prev.map((m) =>
          m.id === agentMsg.id
            ? { ...m, content: m.content || "Sorry, something went wrong." }
            : m,
        ),
      );
    } finally {
      setIsStreaming(false);
    }
  }, []);

  const clearMessages = useCallback(() => {
    setMessages([]);
    setError(null);
  }, []);

  return { messages, isStreaming, error, sendMessage, clearMessages };
}
