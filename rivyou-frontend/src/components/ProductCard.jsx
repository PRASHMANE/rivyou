import { motion } from "framer-motion";

export default function ProductCard({ product }) {

  return (

    <motion.div

      initial={{ opacity: 0, y: 15 }}

      animate={{ opacity: 1, y: 0 }}

      whileHover={{ scale: 1.02 }}

      className="bg-white rounded-xl shadow p-5 mb-4"

    >

      <div className="flex justify-between">

        <h2 className="text-xl font-bold">
          {product.product_name}
        </h2>

        <span>
          ⭐ {product.relevance_score}
        </span>

      </div>

      <p className="text-gray-500">
        {product.category}
      </p>

      <p className="mt-2">
        {product.rank_reason}
      </p>

      <div className="mt-3 flex gap-2 flex-wrap">

        {product.tags.map((tag) => (

          <span
            key={tag}
            className="bg-gray-200 px-2 py-1 rounded"
          >
            {tag}
          </span>

        ))}

      </div>

    </motion.div>

  );
}