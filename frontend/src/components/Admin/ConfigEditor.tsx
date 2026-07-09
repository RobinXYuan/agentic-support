import { useState, useEffect } from "react";
import { fetchAdminConfig, updateAdminConfig } from "../../services/api";
import type { AgentConfig } from "../../types";

export default function ConfigEditor() {
  const [config, setConfig] = useState<AgentConfig | null>(null);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [message, setMessage] = useState<{
    type: "success" | "error";
    text: string;
  } | null>(null);
  const [error, setError] = useState("");

  const loadConfig = async () => {
    try {
      const data = await fetchAdminConfig();
      setConfig(data);
    } catch {
      setError("加载配置失败");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadConfig();
  }, []);

  const handleSave = async () => {
    if (!config) return;
    setSaving(true);
    setMessage(null);
    try {
      await updateAdminConfig(config);
      setMessage({ type: "success", text: "配置已保存" });
    } catch {
      setMessage({ type: "error", text: "保存失败" });
    } finally {
      setSaving(false);
    }
  };

  if (loading) return <p className="p-6 text-gray-400">加载中...</p>;
  if (error) return <p className="p-6 text-red-500">{error}</p>;
  if (!config) return null;

  return (
    <div className="space-y-6">
      {message && (
        <div
          className={`rounded p-3 text-sm ${
            message.type === "success"
              ? "bg-green-50 text-green-700"
              : "bg-red-50 text-red-600"
          }`}
        >
          {message.text}
        </div>
      )}
      {[
        { key: "persona", label: "人格 (Persona)" },
        { key: "tone", label: "语气 (Tone)" },
        { key: "handoff_threshold", label: "转接规则 (Handoff Rules)" },
      ].map(({ key, label }) => (
        <div key={key}>
          <label className="mb-1 block text-sm font-medium text-gray-700">
            {label}
          </label>
          <textarea
            value={config[key as keyof AgentConfig]}
            onChange={(e) => setConfig({ ...config, [key]: e.target.value })}
            rows={3}
            className="w-full rounded border border-gray-300 px-3 py-2 text-sm focus:border-blue-500 focus:outline-none"
          />
        </div>
      ))}
      <div>
        <label className="mb-1 block text-sm font-medium text-gray-700">
          系统提示 (System Prompt)
        </label>
        <textarea
          value={config.system_prompt}
          onChange={(e) =>
            setConfig({ ...config, system_prompt: e.target.value })
          }
          rows={8}
          className="w-full rounded border border-gray-300 px-3 py-2 font-mono text-sm focus:border-blue-500 focus:outline-none"
        />
      </div>
      <button
        onClick={handleSave}
        disabled={saving}
        className="rounded bg-blue-600 px-4 py-2 text-sm font-medium text-white hover:bg-blue-700 disabled:opacity-50"
      >
        {saving ? "保存中..." : "保存配置"}
      </button>
    </div>
  );
}
