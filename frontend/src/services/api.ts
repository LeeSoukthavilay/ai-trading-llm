import axios from "axios";
import { MarketData, PredictionResult, NewsItem } from "@/types";

const API_URL = "http://localhost:8000/api";

export const api = {
  getMarketData: async (): Promise<MarketData[]> => {
    try {
      const response = await axios.get(`${API_URL}/market/historical`);
      // Backend returns { symbol: "...", data: [...] }
      return response.data.data;
    } catch (error) {
      console.error("Error fetching market data", error);
      return [];
    }
  },

  getSentinel: async (): Promise<NewsItem[]> => {
    try {
      const response = await axios.get(`${API_URL}/news/sentiment`);
      return response.data.news;
    } catch (error) {
      console.error("Error fetching sentiment", error);
      return [];
    }
  },

  trainAndPredict: async (): Promise<PredictionResult | null> => {
    try {
      const response = await axios.post(`${API_URL}/prediction/train-predict`);
      return response.data;
    } catch (error) {
      console.error("Error predicting", error);
      return null;
    }
  },
};
