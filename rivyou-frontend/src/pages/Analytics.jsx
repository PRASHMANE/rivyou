import { useEffect, useState } from "react";
import api from "../api/axios";

import StatsCard from "../components/StatsCard";

import {
  Package,
  Users,
  Search,
} from "lucide-react";

export default function Analytics() {

  const [analytics, setAnalytics] = useState(null);

  const [loading, setLoading] = useState(true);

  const [error, setError] = useState("");

  useEffect(() => {

    fetchAnalytics();

  }, []);

  async function fetchAnalytics() {

    try {

      const response = await api.get("/analytics/dashboard/");

      setAnalytics(response.data);

    } catch (err) {

      setError("Failed to load analytics.");

      console.error(err);

    } finally {

      setLoading(false);

    }

  }

  if (loading) {

    return (

      <div className="min-h-screen flex items-center justify-center">

        <h2 className="text-2xl font-semibold">
          Loading Analytics...
        </h2>

      </div>

    );

  }

  if (error) {

    return (

      <div className="min-h-screen flex items-center justify-center">

        <h2 className="text-red-600 text-2xl">
          {error}
        </h2>

      </div>

    );

  }

  return (

    <div className="min-h-screen bg-gray-100 p-8">

      <h1 className="text-4xl font-bold mb-8">

        📊 Analytics Dashboard

      </h1>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">

        <StatsCard

          title="Total Products"

          value={analytics.total_products}

          icon={<Package size={28} className="text-indigo-600" />}

        />

        <StatsCard

          title="Total Users"

          value={analytics.total_users}

          icon={<Users size={28} className="text-green-600" />}

          color="text-green-600"

        />

        <StatsCard

          title="Total Searches"

          value={analytics.total_searches}

          icon={<Search size={28} className="text-orange-600" />}

          color="text-orange-600"

        />

      </div>

    </div>

  );

}