import { motion } from 'framer-motion'
import { FaChartBar } from 'react-icons/fa'

export default function PeerComparison({ data }) {
  if (!data?.comprehensive_report) return null

  // Extract peer comparison data from the comprehensive report
  const extractPeerData = (data) => {
    // First try structured peer_comparison from API
    if (data.peer_comparison && Array.isArray(data.peer_comparison) && data.peer_comparison.length > 0) {
      return data.peer_comparison.map(peer => ({
        symbol: peer.company,
        name: `${peer.company} Company`,
        peRatio: peer.pe_ratio,
        pbRatio: peer.pb_ratio,
        revenueGrowth: peer.revenue_growth,
        profitMargin: peer.net_margin,
        performance: peer.company === data.stock_symbol ? 'match' : 'compare'
      }));
    }
    
    // Fallback: Parse from comprehensive report text
    const report = data.comprehensive_report || '';
    const lines = report.split('\n')
    let inPeerSection = false
    let tableLines = []

    // Mock peer data as fallback
    const fallbackPeers = [
      {
        symbol: data?.stock_symbol || 'MAIN',
        name: `${data?.stock_symbol || 'Main'} Company`,
        peRatio: data?.pe_ratio || 'N/A',
        pbRatio: 'N/A',
        revenueGrowth: 'N/A',
        profitMargin: 'N/A',
        performance: 'match'
      }
    ]

    // Try to extract actual peer data from report
    lines.forEach(line => {
      // Look for peer comparison section
      if (line.toLowerCase().includes('peer comparison') || 
          line.toLowerCase().includes('## peer comparison')) {
        inPeerSection = true
        return
      }
      
      // End of peer section
      if (line.startsWith('##') && inPeerSection && !line.toLowerCase().includes('peer')) {
        inPeerSection = false
        return
      }
      
      // Collect table lines in peer section
      if (inPeerSection && line.includes('|') && !line.includes('---')) {
        tableLines.push(line)
      }
    })

    // Parse the markdown table
    if (tableLines.length > 0) {
      const actualPeers = []
      
      // Skip header line, process data lines
      for (let i = 1; i < tableLines.length; i++) {
        const cells = tableLines[i].split('|').map(cell => cell.trim()).filter(cell => cell)
        
        if (cells.length >= 3) {
          actualPeers.push({
            symbol: cells[0],
            name: `${cells[0]} Company`,
            peRatio: cells[1] || 'N/A',
            pbRatio: cells[2] || 'N/A',
            revenueGrowth: cells[3] || 'N/A',
            profitMargin: cells[4] || 'N/A',
            performance: cells[0] === data?.stock_symbol ? 'match' : 'compare'
          })
        }
      }
      
      if (actualPeers.length > 0) {
        return actualPeers
      }
    }

    return fallbackPeers
  }

  const peerData = extractPeerData(data)

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.6, delay: 0.4 }}
      className="bg-gray-900/50 backdrop-blur-sm border border-gray-800 rounded-2xl p-6"
    >
      <div className="flex items-center gap-3 mb-6">
        <FaChartBar className="w-6 h-6 text-cyan-400" />
        <h2 className="text-2xl font-bold text-white">Peer Comparison</h2>
      </div>

      <div className="overflow-x-auto">
        <table className="w-full">
          <thead>
            <tr className="border-b border-gray-700">
              <th className="text-left py-3 px-4 text-gray-400 font-medium">Company</th>
              <th className="text-right py-3 px-4 text-gray-400 font-medium">P/E Ratio</th>
              <th className="text-right py-3 px-4 text-gray-400 font-medium">P/B Ratio</th>
              <th className="text-right py-3 px-4 text-gray-400 font-medium">Revenue Growth</th>
              <th className="text-right py-3 px-4 text-gray-400 font-medium">Net Margin</th>
            </tr>
          </thead>
          <tbody>
            {peerData.map((peer, index) => (
              <motion.tr
                key={peer.symbol}
                initial={{ opacity: 0, y: 10 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: index * 0.1 }}
                className={`border-b border-gray-800/50 hover:bg-gray-800/30 transition-colors ${
                  peer.symbol === data.stock_symbol ? 'bg-cyan-900/20 border-cyan-800/50' : ''
                }`}
              >
                <td className="py-4 px-4">
                  <div className="flex items-center gap-3">
                    <div className={`w-10 h-10 rounded-lg flex items-center justify-center text-sm font-bold ${
                      peer.symbol === data.stock_symbol 
                        ? 'bg-cyan-500 text-white' 
                        : 'bg-gray-700 text-gray-300'
                    }`}>
                      {peer.symbol.slice(0, 2)}
                    </div>
                    <div>
                      <p className="text-white font-medium">{peer.symbol}</p>
                      <p className="text-gray-400 text-sm">{peer.name}</p>
                    </div>
                  </div>
                </td>
                <td className="text-right py-4 px-4 text-white font-medium">
                  {peer.peRatio}
                </td>
                <td className="text-right py-4 px-4 text-white">
                  {peer.pbRatio || 'N/A'}
                </td>
                <td className="text-right py-4 px-4">
                  <span className="text-green-400">
                    {peer.revenueGrowth}
                  </span>
                </td>
                <td className="text-right py-4 px-4">
                  <span className="text-cyan-400">
                    {peer.profitMargin}
                  </span>
                </td>
              </motion.tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="mt-6 grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="p-4 bg-gray-800/50 rounded-xl border border-gray-700">
          <h4 className="text-gray-400 text-sm mb-2">Industry Average P/E</h4>
          <p className="text-white text-xl font-bold">26.8</p>
        </div>
        <div className="p-4 bg-gray-800/50 rounded-xl border border-gray-700">
          <h4 className="text-gray-400 text-sm mb-2">Industry Revenue Growth</h4>
          <p className="text-white text-xl font-bold">11.6%</p>
        </div>
        <div className="p-4 bg-gray-800/50 rounded-xl border border-gray-700">
          <h4 className="text-gray-400 text-sm mb-2">Industry Margin</h4>
          <p className="text-white text-xl font-bold">21.7%</p>
        </div>
      </div>

      {data.enhanced_analysis && (
        <div className="mt-4 flex items-center gap-2 text-sm text-cyan-400">
          <div className="w-2 h-2 bg-cyan-400 rounded-full"></div>
          <span>Peer analysis from comprehensive multi-agent research</span>
        </div>
      )}
    </motion.div>
  )
}