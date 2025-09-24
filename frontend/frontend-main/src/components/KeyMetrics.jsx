import { motion } from 'framer-motion'
import AnimatedNumber from './AnimatedNumber'

const metrics = [
  {
    key: 'latest_price',
    fallbackKey: 'Latest Price',
    label: 'Latest Price',
    prefix: '$',
    animate: true
  },
  {
    key: 'latest_date',
    fallbackKey: 'Latest Date',
    label: 'Latest Date'
  },
  {
    key: 'week_52_high',
    fallbackKey: '52-Week High',
    label: '52-Week High',
    prefix: '$'
  },
  {
    key: 'week_52_low',
    fallbackKey: '52-Week Low',
    label: '52-Week Low',
    prefix: '$'
  },
  {
    key: 'market_cap',
    fallbackKey: 'Market Capitalization',
    label: 'Market Cap'
  },
  {
    key: 'pe_ratio',
    fallbackKey: 'P/E Ratio',
    label: 'P/E Ratio'
  },
  {
    key: 'rating',
    fallbackKey: 'Analyst Rating',
    label: 'Analyst Rating'
  }
]

export default function KeyMetrics({ data }) {
  // Debug: Log the data to see what we're receiving
  console.log('KeyMetrics received data:', data);

  // Helper function to get data value with fallback
  const getDataValue = (metric) => {
    const value = data[metric.key] || data[metric.fallbackKey] || 'N/A';
    console.log(`Getting value for ${metric.key}:`, value);
    return value;
  };

  return (
    <motion.section
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: 0.5 }}
      className="glass-panel p-6 rounded-2xl"
    >
      <h2 className="text-2xl font-semibold text-cyan-400 mb-6">Key Metrics</h2>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {metrics.map((metric, index) => {
          const value = getDataValue(metric);
          return (
          <motion.div
            key={metric.key}
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.6 + index * 0.05 }}
            whileHover={{ y: -3 }}
            className="bg-gray-900/50 p-4 rounded-xl border border-gray-800 hover:border-cyan-500/30 transition-all"
          >
            <h3 className="text-gray-400 text-sm mb-1">{metric.label}</h3>
            <p className="text-xl font-medium">
              {metric.prefix}
              {metric.animate ? (
                (() => {
                  const cleanedValue = parseFloat(String(value).replace(/[^0-9.]/g, '') || '0');
                  console.log(`Processing ${metric.key}: raw=${value}, cleaned=${cleanedValue}`);
                  return (
                    <AnimatedNumber
                      value={cleanedValue}
                      decimals={metric.key === 'latest_price' ? 2 : 0}
                    />
                  );
                })()
              ) : (
                value
              )}
            </p>
          </motion.div>
          )
        })}
      </div>
    </motion.section>
  )
}