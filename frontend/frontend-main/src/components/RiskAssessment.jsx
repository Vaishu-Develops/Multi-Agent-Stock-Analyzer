import { motion } from 'framer-motion'
import { FiAlertTriangle } from 'react-icons/fi'

const riskLevels = {
  low: { color: 'text-yellow-400', bg: 'bg-yellow-900/20', border: 'border-yellow-800' },
  medium: { color: 'text-orange-400', bg: 'bg-orange-900/20', border: 'border-orange-800' },
  high: { color: 'text-red-400', bg: 'bg-red-900/20', border: 'border-red-800' }
}

export default function RiskAssessment({ data }) {
  const risks = [
    { 
      title: "Market Volatility", 
      description: "The stock has shown a significant range over the past 52 weeks, indicating potential volatility.",
      level: "medium"
    },
    { 
      title: "High Valuation", 
      description: `The P/E ratio of ${data['P/E Ratio']} may suggest that the stock is relatively expensive compared to its earnings.`,
      level: "high"
    },
    { 
      title: "Market Competition", 
      description: "Operates in a highly competitive tech industry where innovation can significantly impact market position.",
      level: "medium"
    }
  ]

  return (
    <motion.section 
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: 0.6 }}
      className="glass-panel p-6 rounded-2xl"
    >
      <h2 className="text-2xl font-semibold text-cyan-400 mb-6">Risk Assessment</h2>
      
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        {risks.map((risk, index) => (
          <motion.div
            key={index}
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.7 + index * 0.1 }}
            whileHover={{ scale: 1.03 }}
            className={`p-4 rounded-xl border ${riskLevels[risk.level].border} ${riskLevels[risk.level].bg} relative overflow-hidden`}
          >
            <div className="absolute top-0 right-0 p-2">
              <FiAlertTriangle className={`text-xl ${riskLevels[risk.level].color}`} />
            </div>
            
            <h3 className={`text-lg font-medium mb-2 ${riskLevels[risk.level].color}`}>{risk.title}</h3>
            <p className="text-gray-300 text-sm">{risk.description}</p>
            
            <div className="mt-4">
              <div className="flex justify-between text-xs text-gray-400 mb-1">
                <span>Risk Level</span>
                <span className="capitalize">{risk.level}</span>
              </div>
              <div className="h-1 bg-gray-800 rounded-full overflow-hidden">
                <div 
                  className={`h-full ${riskLevels[risk.level].color.replace('text', 'bg')} rounded-full`}
                  style={{ width: `${risk.level === 'low' ? '30%' : risk.level === 'medium' ? '60%' : '90%'}` }}
                ></div>
              </div>
            </div>
          </motion.div>
        ))}
      </div>
    </motion.section>
  )
}