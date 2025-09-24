// src/store/store.js
import { create } from 'zustand';

const useStore = create((set) => ({
  // Initial state
  stockData: null,
  loading: false,
  error: null,
  lastUpdated: null,
  aiAgentsActive: false,

  // Actions
  setStockData: (data) => set({ 
    stockData: data,
    lastUpdated: new Date().toISOString(),
    loading: false,
    error: null
  }),

  setLoading: (isLoading) => set({ loading: isLoading }),
  
  setError: (errorMessage) => set({ 
    error: errorMessage,
    loading: false 
  }),

  activateAgents: () => set({ aiAgentsActive: true }),
  
  deactivateAgents: () => set({ aiAgentsActive: false }),

  // Derived state (computed property)
  getAnalystSentiment: () => {
    const data = useStore.getState().stockData;
    if (!data) return 'neutral';
    const rating = data['Analyst Rating']?.toLowerCase();
    if (rating.includes('buy')) return 'positive';
    if (rating.includes('sell')) return 'negative';
    return 'neutral';
  },

  // Async action to fetch stock data
  fetchStockData: async (symbol) => {
    if (!symbol || symbol.trim() === '') {
      useStore.getState().setError('Please enter a valid stock symbol');
      return;
    }

    try {
      useStore.getState().setLoading(true);
      useStore.getState().activateAgents();

      const response = await fetch(`${import.meta.env.VITE_API_BASE_URL}/analyze`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ symbol: symbol.toUpperCase() }),
      });

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(errorData.detail || `API Error: ${response.status}`);
      }

      const data = await response.json();
      useStore.getState().setStockData(data);
    } catch (error) {
      const errorMessage = error.message.includes('fetch')
        ? 'Unable to connect to the analysis service. Please check your connection.'
        : error.message;
      useStore.getState().setError(errorMessage);
      console.error('Fetch error:', error);
    } finally {
      useStore.getState().deactivateAgents();
    }
  },

  // Clear all data
  clearData: () => set({
    stockData: null,
    error: null,
    lastUpdated: null,
    loading: false,
    aiAgentsActive: false
  }),

  // Get quick stock info without full analysis
  fetchQuickData: async (symbol) => {
    try {
      const response = await fetch(`${import.meta.env.VITE_API_BASE_URL}/stocks/${symbol}/basic`);
      if (!response.ok) throw new Error(`API Error: ${response.status}`);
      return await response.json();
    } catch (error) {
      console.error('Quick fetch error:', error);
      return null;
    }
  }
}));

export default useStore;