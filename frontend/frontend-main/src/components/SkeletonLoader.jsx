import { motion } from 'framer-motion';

const SkeletonLoader = ({ className = "", width = "100%", height = "20px" }) => {
  return (
    <motion.div
      className={`skeleton rounded ${className}`}
      style={{ width, height }}
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      transition={{ duration: 0.3 }}
    />
  );
};

const SkeletonCard = ({ className = "" }) => {
  return (
    <div className={`glass-panel p-6 rounded-2xl ${className}`}>
      <SkeletonLoader height="24px" width="60%" className="mb-4" />
      <div className="space-y-3">
        <SkeletonLoader height="16px" width="100%" />
        <SkeletonLoader height="16px" width="80%" />
        <SkeletonLoader height="16px" width="90%" />
      </div>
    </div>
  );
};

const SkeletonMetrics = () => {
  return (
    <div className="glass-panel p-6 rounded-2xl">
      <SkeletonLoader height="24px" width="40%" className="mb-6" />
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {[...Array(6)].map((_, index) => (
          <div key={index} className="bg-gray-900/50 p-4 rounded-xl border border-gray-800">
            <SkeletonLoader height="14px" width="60%" className="mb-2" />
            <SkeletonLoader height="20px" width="80%" />
          </div>
        ))}
      </div>
    </div>
  );
};

export { SkeletonLoader, SkeletonCard, SkeletonMetrics };
export default SkeletonLoader;
