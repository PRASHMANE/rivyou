import { useState } from "react";

export default function SearchBar({ onSearch }) {

  const [query, setQuery] = useState("");

  const submit = (e) => {
    e.preventDefault();

    if (!query.trim()) return;

    onSearch(query);
  };

  return (
    <form
      onSubmit={submit}
      className="flex gap-4 mb-6"
    >
      <input
        className="flex-1 border rounded-lg p-3"
        placeholder="Search products..."
        value={query}
        onChange={(e) => setQuery(e.target.value)}
      />

      <button
        className="bg-black text-white px-6 rounded-lg"
      >
        Search
      </button>
    </form>
  );
}