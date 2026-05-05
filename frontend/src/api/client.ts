const BASE = "/api";

export interface Document {
  id: number;
  title: string;
  content: string;
  status: "pending" | "indexing" | "indexed" | "failed";
  created_at: string;
}

export interface SearchResult {
  id: number;
  title: string;
  excerpt: string;
  score: number;
}

export interface SearchResponse {
  query: string;
  cached: boolean;
  results: SearchResult[];
}

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`${BASE}${path}`, {
    headers: { "Content-Type": "application/json" },
    ...init,
  });
  if (!res.ok) {
    const body = await res.text();
    throw new Error(body || `HTTP ${res.status}`);
  }
  return res.json() as Promise<T>;
}

export const api = {
  search: (q: string) =>
    request<SearchResponse>(`/search/?q=${encodeURIComponent(q)}`),

  createDocument: (data: { title: string; content: string }) =>
    request<Document>("/documents/", {
      method: "POST",
      body: JSON.stringify(data),
    }),

  listDocuments: () =>
    request<{ results: Document[]; count: number }>("/documents/"),
};
