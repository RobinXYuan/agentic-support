import type { Message } from "../types";
import StreamingText from "./StreamingText";
import ToolCallCard from "./ToolCallCard";

interface MessageBubbleProps {
  message: Message;
  isStreaming: boolean;
}

export default function MessageBubble({ message, isStreaming }: MessageBubbleProps) {
  const isUser = message.role === "user";

  return (
    <div className={`flex ${isUser ? "justify-end" : "justify-start"}`}>
      <div
        className={`max-w-[80%] rounded-2xl px-4 py-3 text-sm leading-relaxed ${
          isUser
            ? "bg-blue-600 text-white"
            : "bg-white text-gray-800 shadow-sm ring-1 ring-gray-100"
        }`}
      >
        {isUser ? (
          <p className="whitespace-pre-wrap">{message.content}</p>
        ) : (
          <div className="space-y-3">
            {message.content ? (
              isStreaming ? (
                <StreamingText text={message.content} />
              ) : (
                <p className="whitespace-pre-wrap">{message.content}</p>
              )
            ) : (
              isStreaming && (
                <div className="flex items-center gap-1 py-1">
                  <span className="h-2 w-2 animate-bounce rounded-full bg-gray-400 [animation-delay:0s]" />
                  <span className="h-2 w-2 animate-bounce rounded-full bg-gray-400 [animation-delay:0.15s]" />
                  <span className="h-2 w-2 animate-bounce rounded-full bg-gray-400 [animation-delay:0.3s]" />
                </div>
              )
            )}
            {message.toolCalls && message.toolCalls.length > 0 && (
              <div className="space-y-2">
                {message.toolCalls.map((tc, i) => (
                  <ToolCallCard key={`${tc.name}-${i}`} toolCall={tc} />
                ))}
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
}
