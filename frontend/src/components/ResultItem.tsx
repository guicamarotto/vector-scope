import type { SearchResult } from "../api/client";

interface Props {
  result: SearchResult;
}

function scoreColor(score: number): string {
  if (score >= 0.85) return "text-emerald-400";
  if (score >= 0.65) return "text-yellow-400";
  return "text-gray-500";
}

export default function ResultItem({ result }: Props) {
  return (
    <li className="rounded-lg border border-gray-800 bg-gray-900 px-5 py-4 flex items-start gap-4
                   hover:border-gray-700 transition-colors">
      <div className="flex-1 min-w-0">
        <h3 className="font-semibold text-white truncate">{result.title}</h3>
        <p className="mt-1 text-sm text-gray-400 line-clamp-2">{result.excerpt}</p>
      </div>
      <span className={`shrink-0 text-sm font-mono font-bold ${scoreColor(result.score)}`}>
        {(result.score * 100).toFixed(1)}%
      </span>
    </li>
  );
}
