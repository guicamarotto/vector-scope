import { useEffect, useState } from "react";
import { api, type SearchResult } from "../api/client";
import SearchBar from "../components/SearchBar";
import ResultsList from "../components/ResultsList";
import SearchSkeleton from "../components/SearchSkeleton";

type State = "idle" | "loading" | "success" | "error";

export default function SearchPage() {
  const [query, setQuery] = useState("");
  const [state, setState] = useState<State>("idle");
  const [results, setResults] = useState<SearchResult[]>([]);
  const [cached, setCached] = useState(false);
  const [error, setError] = useState("");
  const [documentCount, setDocumentCount] = useState<number | null>(null);

  useEffect(() => {
    async function loadDocumentCount() {
      try {
        const data = await api.listDocuments();
        setDocumentCount(data.count);
      } catch {
        setDocumentCount(null);
      }
    }

    void loadDocumentCount();
  }, []);

  async function handleSearch() {
    if (!query.trim()) return;
    setState("loading");
    setError("");
    try {
      const data = await api.search(query);
      setResults(data.results);
      setCached(data.cached);
      setState("success");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Search failed.");
      setState("error");
    }
  }

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-3xl font-bold mb-1">Semantic Search</h1>
        <p className="text-sm text-gray-500">
          Find documents by meaning — powered by transformer embeddings and pgvector.
        </p>
        {documentCount !== null && (
          <p className="text-xs text-gray-600 mt-2">
            Indexed corpus size: {documentCount} document{documentCount !== 1 ? "s" : ""}
          </p>
        )}
      </div>

      <SearchBar
        value={query}
        onChange={setQuery}
        onSubmit={handleSearch}
        loading={state === "loading"}
      />

      {state === "loading" && <SearchSkeleton />}

      {state === "success" && (
        <ResultsList results={results} cached={cached} />
      )}

      {state === "error" && (
        <div className="rounded-lg border border-red-800 bg-red-900/20 px-4 py-3 text-sm text-red-300">
          {error}
        </div>
      )}

      {state === "idle" && (
        <p className="text-center text-gray-600 pt-16 text-sm">
          Try: "neural network attention mechanism" or "asynchronous task queues"
        </p>
      )}
    </div>
  );
}
