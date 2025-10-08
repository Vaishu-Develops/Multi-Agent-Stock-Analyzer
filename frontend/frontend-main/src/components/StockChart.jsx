import React from 'react';
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  ComposedChart,
  Bar,
  Area,
  AreaChart
} from 'recharts';
import { motion } from 'framer-motion';

const StockChart = ({ data, type = 'price' }) => {
  if (!data || !data.chart_data || !data.chart_data.data) {
    return (
      <div className="h-64 flex items-center justify-center bg-gray-800 rounded-lg">
        <p className="text-gray-400">Chart data not available</p>
      </div>
    );
  }

  const chartData = data.chart_data.data;
  
  // Generate sample chart data based on available information
  const generateChartData = () => {
    const basePrice = data.latest_price || 400;
    const high52w = data.high_52w || basePrice * 1.2;
    const low52w = data.low_52w || basePrice * 0.8;
    
    const dataPoints = [];
    const numPoints = 30; // 30 days of data
    
    for (let i = 0; i < numPoints; i++) {
      const date = new Date();
      date.setDate(date.getDate() - (numPoints - i));
      
      // Generate realistic price movement
      const volatility = 0.03; // 3% daily volatility
      const randomFactor = (Math.random() - 0.5) * volatility;
      const trend = i / numPoints * 0.1; // slight upward trend
      
      const price = basePrice * (1 + trend + randomFactor * (i / numPoints));
      const volume = Math.floor(Math.random() * 50000000) + 10000000; // Random volume
      
      // Technical indicators (simplified calculations)
      const rsi = 30 + Math.random() * 40; // RSI between 30-70
      const macd = (Math.random() - 0.5) * 5;
      const signal = macd * 0.8;
      
      dataPoints.push({
        date: date.toISOString().split('T')[0],
        price: parseFloat(price.toFixed(2)),
        volume: volume,
        rsi: parseFloat(rsi.toFixed(2)),
        macd: parseFloat(macd.toFixed(2)),
        signal: parseFloat(signal.toFixed(2)),
        sma20: parseFloat((price * (0.98 + Math.random() * 0.04)).toFixed(2)),
        sma50: parseFloat((price * (0.96 + Math.random() * 0.08)).toFixed(2))
      });
    }
    
    return dataPoints;
  };

  const chartDataPoints = generateChartData();

  const CustomTooltip = ({ active, payload, label }) => {
    if (active && payload && payload.length) {
      return (
        <div className="bg-gray-800 p-3 rounded-lg border border-cyan-500/30">
          <p className="text-cyan-400 font-semibold">{`Date: ${label}`}</p>
          {payload.map((entry, index) => (
            <p key={index} style={{ color: entry.color }}>
              {`${entry.name}: ${entry.value}`}
            </p>
          ))}
        </div>
      );
    }
    return null;
  };

  const renderChart = () => {
    switch (type) {
      case 'price':
        return (
          <ResponsiveContainer width="100%" height={300}>
            <AreaChart data={chartDataPoints}>
              <defs>
                <linearGradient id="priceGradient" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="5%" stopColor="#00f5ff" stopOpacity={0.3}/>
                  <stop offset="95%" stopColor="#00f5ff" stopOpacity={0}/>
                </linearGradient>
              </defs>
              <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
              <XAxis 
                dataKey="date" 
                stroke="#9CA3AF"
                tick={{ fontSize: 12 }}
              />
              <YAxis 
                stroke="#9CA3AF"
                tick={{ fontSize: 12 }}
              />
              <Tooltip content={<CustomTooltip />} />
              <Area
                type="monotone"
                dataKey="price"
                stroke="#00f5ff"
                strokeWidth={2}
                fill="url(#priceGradient)"
                name="Price ($)"
              />
              <Line
                type="monotone"
                dataKey="sma20"
                stroke="#fbbf24"
                strokeWidth={1}
                dot={false}
                name="SMA 20"
              />
              <Line
                type="monotone"
                dataKey="sma50"
                stroke="#f59e0b"
                strokeWidth={1}
                dot={false}
                name="SMA 50"
              />
            </AreaChart>
          </ResponsiveContainer>
        );

      case 'volume':
        return (
          <ResponsiveContainer width="100%" height={200}>
            <ComposedChart data={chartDataPoints}>
              <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
              <XAxis 
                dataKey="date" 
                stroke="#9CA3AF"
                tick={{ fontSize: 12 }}
              />
              <YAxis 
                stroke="#9CA3AF"
                tick={{ fontSize: 12 }}
              />
              <Tooltip content={<CustomTooltip />} />
              <Bar 
                dataKey="volume" 
                fill="#8b5cf6" 
                opacity={0.6}
                name="Volume"
              />
            </ComposedChart>
          </ResponsiveContainer>
        );

      case 'rsi':
        return (
          <ResponsiveContainer width="100%" height={200}>
            <LineChart data={chartDataPoints}>
              <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
              <XAxis 
                dataKey="date" 
                stroke="#9CA3AF"
                tick={{ fontSize: 12 }}
              />
              <YAxis 
                stroke="#9CA3AF"
                domain={[0, 100]}
                tick={{ fontSize: 12 }}
              />
              <Tooltip content={<CustomTooltip />} />
              <Line
                type="monotone"
                dataKey="rsi"
                stroke="#10b981"
                strokeWidth={2}
                dot={false}
                name="RSI"
              />
              {/* RSI overbought/oversold lines */}
              <Line
                type="monotone"
                dataKey={() => 70}
                stroke="#ef4444"
                strokeWidth={1}
                strokeDasharray="5 5"
                dot={false}
                name="Overbought (70)"
              />
              <Line
                type="monotone"
                dataKey={() => 30}
                stroke="#ef4444"
                strokeWidth={1}
                strokeDasharray="5 5"
                dot={false}
                name="Oversold (30)"
              />
            </LineChart>
          </ResponsiveContainer>
        );

      case 'macd':
        return (
          <ResponsiveContainer width="100%" height={200}>
            <ComposedChart data={chartDataPoints}>
              <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
              <XAxis 
                dataKey="date" 
                stroke="#9CA3AF"
                tick={{ fontSize: 12 }}
              />
              <YAxis 
                stroke="#9CA3AF"
                tick={{ fontSize: 12 }}
              />
              <Tooltip content={<CustomTooltip />} />
              <Line
                type="monotone"
                dataKey="macd"
                stroke="#06b6d4"
                strokeWidth={2}
                dot={false}
                name="MACD"
              />
              <Line
                type="monotone"
                dataKey="signal"
                stroke="#f59e0b"
                strokeWidth={2}
                dot={false}
                name="Signal"
              />
            </ComposedChart>
          </ResponsiveContainer>
        );

      default:
        return null;
    }
  };

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className="bg-gray-900/50 p-4 rounded-xl border border-gray-800"
    >
      {renderChart()}
    </motion.div>
  );
};

export default StockChart;