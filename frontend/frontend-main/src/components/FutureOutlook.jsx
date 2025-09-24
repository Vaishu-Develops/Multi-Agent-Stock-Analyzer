import { motion } from 'framer-motion'
import { FiArrowUpRight, FiTrendingUp, FiGlobe } from 'react-icons/fi'

const opportunities = [
  {
    title: "Innovation Pipeline",
    description: "Strong history of product innovation with new releases expected this quarter.",
    icon: <FiTrendingUp className="text-green-400 text-2xl" />,
    confidence: "high"
  },
  {
    title: "Market Expansion",
    description: "Growing presence in emerging markets with increasing revenue share.",
    icon: <FiGlobe className="text-cyan-400 text-2xl" />,
    confidence: "medium"
  },
  {
    title: "Financial Health",
    description: "Consistent revenue growth and strong balance sheet position.",
    icon: <FiArrowUpRight className="text-green-400 text-2xl" />,
    confidence: "high"
  }
]

export default function FutureOutlook({ data }) {
  return (
    <motion.section 
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: 0.7 }}
      className="glass-panel p-6 rounded-2xl"
    >
      <h2 className="text-2xl font-semibold text-cyan-400 mb-6">Future Outlook</h2>
      
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        {opportunities.map((opportunity, index) => (
          <motion.div
            key={index}
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.8 + index * 0.1 }}
            whileHover={{ y: -5 }}
            className="bg-gray-900/50 p-4 rounded-xl border border-gray-800 hover:border-green-500/30 transition-all"
          >
            <div className="flex items-start space-x-3">
              <div className="p-2 bg-gray-800 rounded-lg">
                {opportunity.icon}
              </div>
              <div>
                <h3 className="text-lg font-medium text-green-400">{opportunity.title}</h3>
                <p className="text-gray-300 text-sm mt-1">{opportunity.description}</p>
              </div>
            </div>
            
            <div className="mt-4 flex items-center justify-between">
              <div className="text-xs text-gray-400">Confidence: 
                <span className={`ml-1 capitalize ${opportunity.confidence === 'high' ? 'text-green-400' : 'text-cyan-400'}`}>
                  {opportunity.confidence}
                </span>
              </div>
              <div className="flex space-x-1">
                {[...Array(opportunity.confidence === 'high' ? 3 : 2)].map((_, i) => (
                  <div key={i} className="w-2 h-2 rounded-full bg-green-400"></div>
                ))}
              </div>
            </div>
          </motion.div>
        ))}
      </div>
      
      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 1.2 }}
        className="mt-6 p-4 bg-gray-900/30 rounded-lg border border-gray-800"
      >
        <h3 className="text-lg font-medium mb-2">Analyst Consensus</h3>
        <p className="text-gray-300">{data['Analyst Rating']} rating with positive outlook based on:</p>
        <ul className="mt-2 space-y-1 text-sm text-gray-400">
          <li className="flex items-center">
            <div className="w-1.5 h-1.5 rounded-full bg-green-400 mr-2"></div>
            Strong brand loyalty and ecosystem
          </li>
          <li className="flex items-center">
            <div className="w-1.5 h-1.5 rounded-full bg-green-400 mr-2"></div>
            Consistent financial performance
          </li>
          <li className="flex items-center">
            <div className="w-1.5 h-1.5 rounded-full bg-green-400 mr-2"></div>
            Innovation in services segment
          </li>
        </ul>
      </motion.div>
    </motion.section>
  )
}