
'use client';

import React, { useEffect, useState } from 'react';
import { DashboardHeader } from '@/components/DashboardHeader';
import { PriceChart } from '@/components/PriceChart';
import { SentimentCard } from '@/components/SentimentCard';
import { PredictionPanel } from '@/components/PredictionPanel';
import { api } from '@/services/api';
import { MarketData, NewsItem, PredictionResult } from '@/types';
import styles from '@/styles/Page.module.css';

export default function Dashboard() {
    const [marketData, setMarketData] = useState<MarketData[]>([]);
    const [news, setNews] = useState<NewsItem[]>([]);
    const [prediction, setPrediction] = useState<PredictionResult | null>(null);
    const [loadingData, setLoadingData] = useState(true);
    const [loadingTrain, setLoadingTrain] = useState(false);

    useEffect(() => {
        const fetchData = async () => {
            setLoadingData(true);
            try {
                const [data, newsItems] = await Promise.all([
                    api.getMarketData(),
                    api.getSentinel()
                ]);
                setMarketData(data);
                setNews(newsItems);
            } catch (error) {
                console.error("Failed to load initial data", error);
            } finally {
                setLoadingData(false);
            }
        };

        fetchData();
    }, []);

    const handleTrainAndPredict = async () => {
        setLoadingTrain(true);
        try {
            const result = await api.trainAndPredict();
            setPrediction(result);
        } catch (error) {
            console.error("Prediction failed", error);
        } finally {
            setLoadingTrain(false);
        }
    };

    return (
        <main className={styles.main}>
            <DashboardHeader />
            
            <div className={styles.content}>
                <div className={styles.grid}>
                    {/* Top Row: Chart & Prediction Control */}
                    <div className={styles.chartSection}>
                         <PriceChart data={marketData} />
                    </div>
                    
                    <div>
                        <PredictionPanel 
                            prediction={prediction} 
                            loading={loadingTrain} 
                            onTrain={handleTrainAndPredict} 
                        />
                    </div>
                </div>

                {/* Bottom Row: Sentiment Analysis (Full Width or Grid) */}
                <div className={styles.grid}>
                    <div className={styles.fullWidth}>
                        <SentimentCard news={news} loading={loadingData} />
                    </div>
                </div>
            </div>
        </main>
    );
}
