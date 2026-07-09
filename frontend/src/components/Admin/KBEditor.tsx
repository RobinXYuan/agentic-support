import { useState, useEffect } from "react";
import {
  fetchKBItems,
  createKBItem,
  updateKBItem,
  deleteKBItem,
} from "../../services/api";
import type { KBItem } from "../../types";

const EMPTY_ITEM: Omit<KBItem, "id"> = { title: "", content: "", tags: [] };

export default function KBEditor() {
  const [items, setItems] = useState<KBItem[]>([]);
  const [selectedId, setSelectedId] = useState<string | null>(null);
  const [editItem, setEditItem] = useState<KBItem | null>(null);
  const [tagsInput, setTagsInput] = useState("");
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [message, setMessage] = useState<{
    type: "success" | "error";
    text: string;
  } | null>(null);
  const [error, setError] = useState("");

  const loadItems = async () => {
    try {
      const data = await fetchKBItems();
      setItems(data);
    } catch {
      setError("加载知识库失败");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadItems();
  }, []);

  const selectItem = (item: KBItem) => {
    setSelectedId(item.id);
    setEditItem({ ...item });
    setTagsInput(item.tags.join(", "));
    setMessage(null);
  };

  const handleNew = () => {
    setSelectedId(null);
    setEditItem({ id: "", ...EMPTY_ITEM });
    setTagsInput("");
    setMessage(null);
  };

  const handleSave = async () => {
    if (!editItem) return;
    setSaving(true);
    setMessage(null);
    try {
      const payload: KBItem = {
        ...editItem,
        tags: tagsInput
          .split(",")
          .map((t) => t.trim())
          .filter(Boolean),
      };
      if (selectedId) {
        await updateKBItem(selectedId, payload);
      } else {
        await createKBItem(payload);
      }
      setMessage({ type: "success", text: "保存成功" });
      await loadItems();
      if (!selectedId) {
        setSelectedId(null);
        setEditItem(null);
        setTagsInput("");
      }
    } catch {
      setMessage({ type: "error", text: "保存失败" });
    } finally {
      setSaving(false);
    }
  };

  const handleDelete = async () => {
    if (!selectedId) return;
    if (!confirm("确定删除该条目？")) return;
    try {
      await deleteKBItem(selectedId);
      setSelectedId(null);
      setEditItem(null);
      await loadItems();
    } catch {
      setMessage({ type: "error", text: "删除失败" });
    }
  };

  if (loading) return <p className="p-6 text-gray-400">加载中...</p>;
  if (error) return <p className="p-6 text-red-500">{error}</p>;

  return (
    <div className="flex h-full -m-6">
      <div className="w-64 flex-shrink-0 border-r bg-white">
        <div className="flex items-center justify-between border-b px-4 py-3">
          <h3 className="text-sm font-medium text-gray-900">知识库条目</h3>
          <button
            onClick={handleNew}
            className="rounded bg-blue-600 px-2 py-1 text-xs font-medium text-white hover:bg-blue-700"
          >
            新增
          </button>
        </div>
        <div
          className="overflow-y-auto"
          style={{ maxHeight: "calc(100vh - 220px)" }}
        >
          {items.map((item) => (
            <button
              key={item.id}
              onClick={() => selectItem(item)}
              className={`w-full border-l-2 px-4 py-2.5 text-left text-sm transition-colors hover:bg-gray-50 ${
                selectedId === item.id
                  ? "border-blue-600 bg-blue-50"
                  : "border-transparent"
              }`}
            >
              <p className="truncate font-medium text-gray-900">
                {item.title}
              </p>
              <p className="truncate text-xs text-gray-500">{item.id}</p>
            </button>
          ))}
        </div>
      </div>

      <div className="flex-1 p-6">
        {editItem ? (
          <div className="space-y-4">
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
            <div>
              <label className="mb-1 block text-sm font-medium text-gray-700">
                标题
              </label>
              <input
                type="text"
                value={editItem.title}
                onChange={(e) =>
                  setEditItem({ ...editItem, title: e.target.value })
                }
                className="w-full rounded border border-gray-300 px-3 py-2 text-sm focus:border-blue-500 focus:outline-none"
              />
            </div>
            <div>
              <label className="mb-1 block text-sm font-medium text-gray-700">
                内容
              </label>
              <textarea
                value={editItem.content}
                onChange={(e) =>
                  setEditItem({ ...editItem, content: e.target.value })
                }
                rows={6}
                className="w-full rounded border border-gray-300 px-3 py-2 text-sm focus:border-blue-500 focus:outline-none"
              />
            </div>
            <div>
              <label className="mb-1 block text-sm font-medium text-gray-700">
                标签 (逗号分隔)
              </label>
              <input
                type="text"
                value={tagsInput}
                onChange={(e) => setTagsInput(e.target.value)}
                className="w-full rounded border border-gray-300 px-3 py-2 text-sm focus:border-blue-500 focus:outline-none"
              />
            </div>
            <div className="flex gap-3">
              <button
                onClick={handleSave}
                disabled={saving}
                className="rounded bg-blue-600 px-4 py-2 text-sm font-medium text-white hover:bg-blue-700 disabled:opacity-50"
              >
                {saving ? "保存中..." : "保存"}
              </button>
              {selectedId && (
                <button
                  onClick={handleDelete}
                  className="rounded border border-red-300 px-4 py-2 text-sm font-medium text-red-600 hover:bg-red-50"
                >
                  删除
                </button>
              )}
            </div>
          </div>
        ) : (
          <p className="text-gray-400">选择一个条目或创建新条目</p>
        )}
      </div>
    </div>
  );
}
