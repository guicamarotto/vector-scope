interface Props {
  value: string;
  onChange: (v: string) => void;
  onSubmit: () => void;
  loading: boolean;
}

export default function SearchBar({ value, onChange, onSubmit, loading }: Props) {
  return (
    <form
      onSubmit={(e) => {
        e.preventDefault();
        onSubmit();
      }}
      className="flex gap-3"
    >
      <input
        type="text"
        value={value}
        onChange={(e) => onChange(e.target.value)}
        placeholder="Search by meaning, not just keywords…"
        className="flex-1 rounded-lg border border-gray-700 bg-gray-900 px-4 py-3 text-sm
                   placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-indigo-500"
        autoFocus
      />
      <button
        type="submit"
        disabled={loading || !value.trim()}
        className="rounded-lg bg-indigo-600 px-5 py-3 text-sm font-semibold text-white
                   hover:bg-indigo-500 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
      >
        {loading ? "Searching…" : "Search"}
      </button>
    </form>
  );
}
