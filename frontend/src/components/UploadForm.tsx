import { useState } from "react";
import { api } from "../api/client";
import StatusBadge from "../components/StatusBadge";

type FormState = "idle" | "loading" | "success" | "error";

export default function UploadForm() {
  const [title, setTitle] = useState("");
  const [content, setContent] = useState("");
  const [state, setState] = useState<FormState>("idle");
  const [error, setError] = useState("");
  const [docStatus, setDocStatus] = useState<"pending" | "indexing" | "indexed" | "failed">("pending");

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    setState("loading");
    setError("");
    try {
      const doc = await api.createDocument({ title, content });
      setDocStatus(doc.status);
      setState("success");
      setTitle("");
      setContent("");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Upload failed.");
      setState("error");
    }
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-5">
      <div>
        <label className="block text-sm font-medium text-gray-300 mb-1">Title</label>
        <input
          type="text"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          required
          placeholder="e.g. Introduction to Transformers"
          className="w-full rounded-lg border border-gray-700 bg-gray-900 px-4 py-3 text-sm
                     placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-indigo-500"
        />
      </div>

      <div>
        <label className="block text-sm font-medium text-gray-300 mb-1">Content</label>
        <textarea
          value={content}
          onChange={(e) => setContent(e.target.value)}
          required
          rows={8}
          placeholder="Paste your document content here…"
          className="w-full rounded-lg border border-gray-700 bg-gray-900 px-4 py-3 text-sm
                     placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-indigo-500 resize-none"
        />
      </div>

      <button
        type="submit"
        disabled={state === "loading"}
        className="rounded-lg bg-indigo-600 px-6 py-3 text-sm font-semibold text-white
                   hover:bg-indigo-500 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
      >
        {state === "loading" ? "Uploading…" : "Upload Document"}
      </button>

      {state === "success" && (
        <div className="rounded-lg border border-emerald-800 bg-emerald-900/20 px-4 py-3 flex items-center gap-3">
          <span className="text-sm text-emerald-300">Document uploaded.</span>
          <StatusBadge status={docStatus} />
          <span className="text-xs text-gray-500">Indexing runs in the background.</span>
        </div>
      )}

      {state === "error" && (
        <div className="rounded-lg border border-red-800 bg-red-900/20 px-4 py-3 text-sm text-red-300">
          {error}
        </div>
      )}
    </form>
  );
}
