import { motion } from 'framer-motion'

export default function LoadingIndicator() {
  return (
    <div className="flex flex-col items-center justify-center space-y-4">
      <motion.div
        animate={{ 
          rotate: 360,
        }}
        transition={{ 
          duration: 2,
          repeat: Infinity,
          ease: "linear"
        }}
        className="w-12 h-12 rounded-full border-4 border-cyan-500 border-t-transparent"
      ></motion.div>
      
      <motion.div
        initial={{ opacity: 0, y: 10 }}
        animate={{ opacity: 1, y: 0 }}
        className="text-center"
      >
        <h3 className="text-lg font-medium text-cyan-400">Quantum AI Analyzing</h3>
        <p className="text-sm text-gray-400 mt-1">Processing real-time market data</p>
      </motion.div>
    </div>
  )
}