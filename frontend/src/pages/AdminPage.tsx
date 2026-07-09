import { useState } from "react";
import { clearAuthCredentials } from "../services/api";
import LoginGate from "../components/Admin/LoginGate";
import ConfigEditor from "../components/Admin/ConfigEditor";
import KBEditor from "../components/Admin/KBEditor";

export default function AdminPage() {
  const [tab, setTab] = useState<"config" | "kb">("config");

  return (
    <LoginGate>
      <div className="flex h-screen flex-col bg-gray-50">
        <header className="flex-shrink-0 border-b bg-white px-6 py-4">
          <div className="flex items-center justify-between">
            <h1 className="text-lg font-semibold text-gray-900">
              Admin Panel
            </h1>
            <button
              onClick={() => {
                clearAuthCredentials();
                window.location.reload();
              }}
              className="text-sm text-gray-500 hover:text-gray-700"
            >
              退出登录
            </button>
          </div>
          <nav className="mt-3 flex gap-4 border-t pt-3">
            {(["config", "kb"] as const).map((t) => (
              <button
                key={t}
                onClick={() => setTab(t)}
                className={`text-sm font-medium transition-colors ${
                  tab === t
                    ? "text-blue-600"
                    : "text-gray-500 hover:text-gray-700"
                }`}
              >
                {t === "config" ? "Agent 配置" : "知识库"}
              </button>
            ))}
          </nav>
        </header>
        <main className="flex-1 overflow-auto p-6">
          {tab === "config" ? <ConfigEditor /> : <KBEditor />}
        </main>
      </div>
    </LoginGate>
  );
}
