import type { SearchResult } from "../api/client";
import ResultItem from "./ResultItem";

interface Props {
  results: SearchResult[];
  cached: boolean;
}

export default function ResultsList({ results, cached }: Props) {
  if (results.length === 0) {
    return (
      <p className="text-center text-gray-500 py-16">No results found. Try a different query.</p>
    );
  }

  return (
    <div>
      <div className="flex items-center justify-between mb-4">
        <span className="text-sm text-gray-400">{results.length} result{results.length !== 1 ? "s" : ""}</span>
        {cached && (
          <span className="text-xs bg-indigo-900/50 text-indigo-300 px-2 py-0.5 rounded-full">
            cached
          </span>
        )}
      </div>
      <ul className="space-y-3">
        {results.map((r) => (
          <ResultItem key={r.id} result={r} />
        ))}
      </ul>
    </div>
  );
}
