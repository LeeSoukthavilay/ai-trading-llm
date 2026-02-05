export interface MarketData {
  Date: string;
  Gold_Close: number;
  USD_Index: number;
}

export interface PredictionResult {
  symbol: string;
  predicted_price: number;
  currency: string;
}

export interface NewsItem {
  title: string;
  link: string;
  pub_date: string;
  sentiment: string;
  direction: string;
  score: number;
}
