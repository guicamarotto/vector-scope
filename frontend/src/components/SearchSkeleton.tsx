export default function SearchSkeleton() {
  return (
    <ul className="space-y-3 mt-6">
      {Array.from({ length: 4 }).map((_, i) => (
        <li
          key={i}
          className="rounded-lg border border-gray-800 bg-gray-900 px-5 py-4 animate-pulse"
        >
          <div className="h-4 bg-gray-800 rounded w-2/5 mb-3" />
          <div className="h-3 bg-gray-800 rounded w-full mb-1" />
          <div className="h-3 bg-gray-800 rounded w-3/4" />
        </li>
      ))}
    </ul>
  );
}
