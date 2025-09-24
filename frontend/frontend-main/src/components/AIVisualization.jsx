import { motion } from 'framer-motion'
import { FiCpu, FiDatabase, FiBarChart2 } from 'react-icons/fi'

function AIVisualization({ analyzing = false }) {
  return (
    <motion.div 
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      transition={{ delay: 0.4 }}
      className="glass-panel p-6 rounded-2xl"
    >
      <h2 className="text-2xl font-semibold text-cyan-400 mb-6">AI Analysis Engine</h2>
      
      <div className="relative h-40 md:h-60">
        {/* Connection lines */}
        <svg className="absolute inset-0 w-full h-full" viewBox="0 0 100 100" preserveAspectRatio="none">
          <path 
            d="M20,50 Q50,20 80,50" 
            stroke="url(#gradient1)" 
            strokeWidth="0.5" 
            fill="none" 
            strokeDasharray={analyzing ? "4 2" : "0"}
          />
          <path 
            d="M20,50 Q50,80 80,50" 
            stroke="url(#gradient2)" 
            strokeWidth="0.5" 
            fill="none" 
            strokeDasharray={analyzing ? "4 2" : "0"}
          />
          <defs>
            <linearGradient id="gradient1" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" stopColor="#00F5FF" stopOpacity="0.7" />
              <stop offset="100%" stopColor="#00FF88" stopOpacity="0.3" />
            </linearGradient>
            <linearGradient id="gradient2" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" stopColor="#00FF88" stopOpacity="0.7" />
              <stop offset="100%" stopColor="#00F5FF" stopOpacity="0.3" />
            </linearGradient>
          </defs>
        </svg>
        
        {/* Agent nodes */}
        <div className="absolute left-1/4 top-1/2 transform -translate-x-1/2 -translate-y-1/2">
          <motion.div
            animate={analyzing ? { 
              boxShadow: ["0 0 0 0px rgba(0, 245, 255, 0)", "0 0 0 10px rgba(0, 245, 255, 0.2)", "0 0 0 0px rgba(0, 245, 255, 0)"],
            } : {}}
            transition={analyzing ? { 
              duration: 2,
              repeat: Infinity,
              ease: "easeInOut"
            } : {}}
            className="w-12 h-12 md:w-16 md:h-16 rounded-full bg-gray-900 border-2 border-cyan-500 flex items-center justify-center"
          >
            <FiCpu className="text-cyan-400 text-xl md:text-2xl" />
          </motion.div>
          <p className="text-center text-xs mt-2 text-cyan-400">Data Agent</p>
        </div>
        
        <div className="absolute left-1/2 top-1/4 transform -translate-x-1/2 -translate-y-1/2">
          <motion.div
            animate={analyzing ? { 
              boxShadow: ["0 0 0 0px rgba(0, 255, 136, 0)", "0 0 0 10px rgba(0, 255, 136, 0.2)", "0 0 0 0px rgba(0, 255, 136, 0)"],
            } : {}}
            transition={analyzing ? { 
              duration: 2,
              repeat: Infinity,
              delay: 0.5,
              ease: "easeInOut"
            } : {}}
            className="w-12 h-12 md:w-16 md:h-16 rounded-full bg-gray-900 border-2 border-green-500 flex items-center justify-center"
          >
            <FiDatabase className="text-green-400 text-xl md:text-2xl" />
          </motion.div>
          <p className="text-center text-xs mt-2 text-green-400">Analysis Agent</p>
        </div>
        
        <div className="absolute left-3/4 top-1/2 transform -translate-x-1/2 -translate-y-1/2">
          <motion.div
            animate={analyzing ? { 
              boxShadow: ["0 0 0 0px rgba(0, 245, 255, 0)", "0 0 0 10px rgba(0, 245, 255, 0.2)", "0 0 0 0px rgba(0, 245, 255, 0)"],
            } : {}}
            transition={analyzing ? { 
              duration: 2,
              repeat: Infinity,
              delay: 1,
              ease: "easeInOut"
            } : {}}
            className="w-12 h-12 md:w-16 md:h-16 rounded-full bg-gray-900 border-2 border-cyan-500 flex items-center justify-center"
          >
            <FiBarChart2 className="text-cyan-400 text-xl md:text-2xl" />
          </motion.div>
          <p className="text-center text-xs mt-2 text-cyan-400">Reporting Agent</p>
        </div>
      </div>
      
      <div className="mt-6 text-center">
        {analyzing ? (
          <motion.p
            animate={{ opacity: [0.6, 1, 0.6] }}
            transition={{ duration: 2, repeat: Infinity }}
            className="text-cyan-400 text-sm"
          >
            Processing live market data...
          </motion.p>
        ) : (
          <p className="text-green-400 text-sm">Analysis complete</p>
        )}
      </div>
    </motion.div>
  )
}

export default AIVisualization;
