import { useState } from "react";
import api from "../api/axios";

import Navbar from "../components/Navbar";
import SearchBar from "../components/SearchBar";
import ProductCard from "../components/ProductCard";
import StatsCard from "../components/StatsCard";

export default function Dashboard() {
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);
  const [query, setQuery] = useState("");
  const [category, setCategory] = useState("");
  const [limit, setLimit] = useState(20);
  const [error, setError] = useState("");

  const searchProducts = async (searchQuery = query) => {
    if (!searchQuery.trim()) return;

    setLoading(true);
    setError("");

    try {
      const params = new URLSearchParams({
        q: searchQuery,
        limit,
      });

      if (category) {
        params.append("category_filter", category);
      }

      const response = await api.get(
        `/products/search/?${params.toString()}`
      );

      setResults(response.data.results || []);
      setQuery(searchQuery);
    } catch (err) {
      console.error(err);
      setError("Unable to fetch products.");
    } finally {
      setLoading(false);
    }
  };

  const uniqueCategories = [...new Set(results.map((p) => p.category))];

  return (
    <div className="min-h-screen bg-gray-100">

      <Navbar />

      <div className="max-w-7xl mx-auto p-8">

        {/* Heading */}

        <div className="mb-8">

          <h1 className="text-4xl font-bold">
            Product Search Dashboard
          </h1>

          <p className="text-gray-500 mt-2">
            Intelligent relevance-based search
          </p>

        </div>

        {/* Statistics */}

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">

          <StatsCard
            title="Products Found"
            value={results.length}
          />

          <StatsCard
            title="Categories"
            value={uniqueCategories.length}
          />

          <StatsCard
            title="Current Query"
            value={query || "-"}
          />

        </div>

        {/* Search Controls */}

        <div className="bg-white rounded-xl shadow p-6 mb-8">

          <SearchBar
            onSearch={searchProducts}
          />

          <div className="flex flex-wrap gap-4 mt-4">

            <select
              className="border rounded-lg p-3"
              value={category}
              onChange={(e) =>
                setCategory(e.target.value)
              }
            >
              <option value="">
                All Categories
              </option>

              <option value="Smartphones">
                Smartphones
              </option>

              <option value="Chargers">
                Chargers
              </option>

              <option value="Back Covers">
                Back Covers
              </option>

            </select>

            <select
              className="border rounded-lg p-3"
              value={limit}
              onChange={(e) =>
                setLimit(Number(e.target.value))
              }
            >
              <option value={10}>10 Results</option>
              <option value={20}>20 Results</option>
              <option value={50}>50 Results</option>
              <option value={100}>100 Results</option>
            </select>

            <button
              onClick={() => searchProducts(query)}
              className="bg-blue-600 text-white px-6 rounded-lg"
            >
              Apply Filters
            </button>

          </div>

        </div>

        {/* Error */}

        {error && (
          <div className="bg-red-100 text-red-700 p-4 rounded-lg mb-6">
            {error}
          </div>
        )}

        {/* Loading */}

        {loading && (
          <div className="text-center py-20">

            <div className="text-2xl font-bold">
              Loading...
            </div>

          </div>
        )}

        {/* Empty */}

        {!loading &&
          results.length === 0 &&
          query && (
            <div className="bg-white rounded-xl shadow p-12 text-center">

              <h2 className="text-2xl font-bold">
                No Products Found
              </h2>

              <p className="text-gray-500 mt-2">
                Try another keyword.
              </p>

            </div>
          )}

        {/* Results */}

        {!loading &&
          results.length > 0 && (

            <div className="space-y-5">

              {results.map((product) => (

                <ProductCard
                  key={product.id}
                  product={product}
                />

              ))}

            </div>

          )}

      </div>

    </div>
  );
}