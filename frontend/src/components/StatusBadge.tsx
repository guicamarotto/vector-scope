type Status = "pending" | "indexing" | "indexed" | "failed";

const config: Record<Status, { label: string; className: string }> = {
  pending:  { label: "Pending",  className: "bg-gray-700 text-gray-300" },
  indexing: { label: "Indexing", className: "bg-yellow-900/50 text-yellow-300" },
  indexed:  { label: "Indexed",  className: "bg-emerald-900/50 text-emerald-300" },
  failed:   { label: "Failed",   className: "bg-red-900/50 text-red-300" },
};

export default function StatusBadge({ status }: { status: Status }) {
  const { label, className } = config[status] ?? config.pending;
  return (
    <span className={`inline-block text-xs font-medium px-2 py-0.5 rounded-full ${className}`}>
      {label}
    </span>
  );
}
