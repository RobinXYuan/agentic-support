import { useChat } from "../hooks/useChat";
import ChatWindow from "../components/ChatWindow";

export default function ChatPage() {
  const { messages, isStreaming, error, sendMessage } = useChat();

  return (
    <div className="flex h-screen flex-col bg-gray-50">
      <header className="flex-shrink-0 border-b bg-white px-6 py-4">
        <h1 className="text-lg font-semibold text-gray-900">TeamFlow Support</h1>
      </header>
      <ChatWindow
        messages={messages}
        isStreaming={isStreaming}
        error={error}
        onSend={sendMessage}
      />
    </div>
  );
}
