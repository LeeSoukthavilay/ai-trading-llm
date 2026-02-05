
import React from 'react';
import { MarketData } from '@/types';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import styles from '@/styles/components/PriceChart.module.css';

interface Props {
  data: MarketData[];
}

export const PriceChart: React.FC<Props> = ({ data }) => {
  return (
    <div className={styles.chartCard}>
      <div className={styles.header}>
        <h2 className={styles.title}>Market Overview</h2>
        <p className={styles.subtitle}>Gold Price (GC=F) vs USD Index (DX-Y)</p>
      </div>
      
      <div className={styles.chartContainer}>
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={data}>
            <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#f1f5f9" />
            <XAxis 
                dataKey="Date" 
                tick={{fontSize: 12, fill: '#94a3b8'}} 
                tickLine={false}
                axisLine={false}
                minTickGap={50}
                tickFormatter={(val) => new Date(val).toLocaleDateString()}
            />
            <YAxis 
                yAxisId="left" 
                tick={{fontSize: 12, fill: '#eab308'}} 
                tickLine={false}
                axisLine={false}
                domain={['auto', 'auto']}
            />
            <YAxis 
                yAxisId="right" 
                orientation="right" 
                tick={{fontSize: 12, fill: '#64748b'}} 
                tickLine={false}
                axisLine={false}
                domain={['auto', 'auto']}
            />
            <Tooltip 
                contentStyle={{ borderRadius: '8px', border: 'none', boxShadow: '0 4px 6px -1px rgb(0 0 0 / 0.1)' }}
                itemStyle={{ fontSize: '12px' }}
                labelStyle={{ fontSize: '12px', color: '#64748b', marginBottom: '8px' }}
                labelFormatter={(label) => new Date(label).toLocaleDateString()}
            />
            <Legend wrapperStyle={{ paddingTop: '20px' }} />
            <Line 
                yAxisId="left"
                type="monotone" 
                dataKey="Gold_Close" 
                stroke="#eab308" 
                strokeWidth={2} 
                dot={false} 
                name="Gold Price ($)"
            />
            <Line 
                yAxisId="right"
                type="monotone" 
                dataKey="USD_Index" 
                stroke="#64748b" 
                strokeWidth={2} 
                dot={false}
                strokeDasharray="5 5"
                name="USD Index"
            />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
};
