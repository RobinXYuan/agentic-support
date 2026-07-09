import type { ToolCall } from "../types";

interface ToolCallCardProps {
  toolCall: ToolCall;
}

const TOOL_LABELS: Record<string, string> = {
  search_knowledge_base: "Searching knowledge base",
  query_order_status: "Looking up order",
  query_ticket_status: "Checking ticket status",
  handoff_to_human: "Transferring to human",
};

export default function ToolCallCard({ toolCall }: ToolCallCardProps) {
  const label = TOOL_LABELS[toolCall.name] || toolCall.name;
  const isRunning = toolCall.status === "running";
  const isError = toolCall.status === "error";

  return (
    <div
      className={`rounded-lg border px-3 py-2 text-xs ${
        isError
          ? "border-red-200 bg-red-50 text-red-700"
          : isRunning
            ? "border-blue-200 bg-blue-50 text-blue-700"
            : "border-gray-200 bg-gray-50 text-gray-600"
      }`}
    >
      <div className="flex items-center gap-2">
        {isRunning && (
          <svg
            className="h-3 w-3 animate-spin text-blue-500"
            xmlns="http://www.w3.org/2000/svg"
            fill="none"
            viewBox="0 0 24 24"
          >
            <circle
              className="opacity-25"
              cx="12"
              cy="12"
              r="10"
              stroke="currentColor"
              strokeWidth="4"
            />
            <path
              className="opacity-75"
              fill="currentColor"
              d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z"
            />
          </svg>
        )}
        {!isRunning && (
          <svg
            className={`h-3 w-3 ${isError ? "text-red-400" : "text-green-500"}`}
            xmlns="http://www.w3.org/2000/svg"
            viewBox="0 0 20 20"
            fill="currentColor"
          >
            <path
              fillRule="evenodd"
              d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.857-9.809a.75.75 0 00-1.214-.882l-3.483 4.79-1.88-1.88a.75.75 0 10-1.06 1.061l2.5 2.5a.75.75 0 001.137-.089l4-5.5z"
              clipRule="evenodd"
            />
          </svg>
        )}
        <span className="font-medium">{label}</span>
      </div>
      {toolCall.output && (
        <p className="mt-1 text-gray-500">{toolCall.output}</p>
      )}
    </div>
  );
}
