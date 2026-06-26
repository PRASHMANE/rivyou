export default function StatsCard({
  title,
  value,
  icon = null,
  color = "text-indigo-600",
}) {
  return (
    <div className="bg-white rounded-2xl shadow-md border border-gray-100 p-6 transition-all duration-300 hover:-translate-y-1 hover:shadow-xl">

      <div className="flex items-center justify-between">

        <div>
          <p className="text-sm font-medium text-gray-500 uppercase tracking-wide">
            {title}
          </p>

          <h2 className={`mt-3 text-4xl font-bold ${color}`}>
            {value}
          </h2>
        </div>

        {icon && (
          <div className="w-14 h-14 rounded-full bg-indigo-100 flex items-center justify-center">
            {icon}
          </div>
        )}

      </div>

    </div>
  );
}