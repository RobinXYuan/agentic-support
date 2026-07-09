import type { AgentConfig, ChatEvent, ChatRequest, KBItem } from "../types";

export async function* streamChat(
  request: ChatRequest,
): AsyncGenerator<ChatEvent> {
  if (!request.message.trim()) {
    throw new Error("Message cannot be empty");
  }

  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), 120000);

  let response: Response;
  try {
    response = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(request),
      signal: controller.signal,
    });
  } catch (e) {
    clearTimeout(timeoutId);
    if ((e as Error).name === "AbortError") {
      throw new Error("Request timed out. Please try again.");
    }
    throw new Error("Connection failed. Please check your network and try again.");
  }

  clearTimeout(timeoutId);

  if (!response.ok) {
    let detail = "An error occurred";
    try {
      const body = await response.json();
      detail = body.detail || detail;
    } catch {}
    throw new Error(detail);
  }

  const reader = response.body?.getReader();
  if (!reader) {
    throw new Error("Streaming is not supported in this browser.");
  }

  const decoder = new TextDecoder();
  let buffer = "";

  try {
    while (true) {
      const { done, value } = await reader.read();
      if (done) break;

      buffer += decoder.decode(value, { stream: true });
      const lines = buffer.split("\n");
      buffer = lines.pop() || "";

      for (const line of lines) {
        const trimmed = line.trim();
        if (trimmed.startsWith("data: ")) {
          const json = trimmed.slice(6);
          if (json) {
            yield JSON.parse(json) as ChatEvent;
          }
        }
      }
    }
  } finally {
    reader.releaseLock();
  }
}

function getAuthHeaders(): Record<string, string> {
  const creds = sessionStorage.getItem("admin_credentials");
  if (!creds) return { "Content-Type": "application/json" };
  return {
    "Content-Type": "application/json",
    Authorization: `Basic ${btoa(creds)}`,
  };
}

function setAuthCredentials(username: string, password: string) {
  sessionStorage.setItem("admin_credentials", `${username}:${password}`);
}

export function clearAuthCredentials() {
  sessionStorage.removeItem("admin_credentials");
}

export function isAuthenticated(): boolean {
  return !!sessionStorage.getItem("admin_credentials");
}

export async function verifyLogin(
  username: string,
  password: string,
): Promise<boolean> {
  const resp = await fetch("/api/admin/config", {
    headers: {
      Authorization: `Basic ${btoa(`${username}:${password}`)}`,
    },
  });
  if (resp.ok) {
    setAuthCredentials(username, password);
    return true;
  }
  return false;
}

export async function fetchAdminConfig(): Promise<AgentConfig> {
  const resp = await fetch("/api/admin/config", { headers: getAuthHeaders() });
  if (resp.status === 401) {
    clearAuthCredentials();
    throw new Error("Unauthorized");
  }
  if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
  return resp.json();
}

export async function updateAdminConfig(config: AgentConfig): Promise<void> {
  const resp = await fetch("/api/admin/config", {
    method: "PUT",
    headers: getAuthHeaders(),
    body: JSON.stringify(config),
  });
  if (resp.status === 401) {
    clearAuthCredentials();
    throw new Error("Unauthorized");
  }
  if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
}

export async function fetchKBItems(): Promise<KBItem[]> {
  const resp = await fetch("/api/admin/kb", { headers: getAuthHeaders() });
  if (resp.status === 401) {
    clearAuthCredentials();
    throw new Error("Unauthorized");
  }
  if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
  return resp.json();
}

export async function createKBItem(item: Omit<KBItem, "id">): Promise<KBItem> {
  const resp = await fetch("/api/admin/kb", {
    method: "POST",
    headers: getAuthHeaders(),
    body: JSON.stringify(item),
  });
  if (resp.status === 401) {
    clearAuthCredentials();
    throw new Error("Unauthorized");
  }
  if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
  return resp.json();
}

export async function updateKBItem(
  id: string,
  item: KBItem,
): Promise<KBItem> {
  const resp = await fetch(`/api/admin/kb/${id}`, {
    method: "PUT",
    headers: getAuthHeaders(),
    body: JSON.stringify(item),
  });
  if (resp.status === 401) {
    clearAuthCredentials();
    throw new Error("Unauthorized");
  }
  if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
  return resp.json();
}

export async function deleteKBItem(id: string): Promise<void> {
  const resp = await fetch(`/api/admin/kb/${id}`, {
    method: "DELETE",
    headers: getAuthHeaders(),
  });
  if (resp.status === 401) {
    clearAuthCredentials();
    throw new Error("Unauthorized");
  }
  if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
}
