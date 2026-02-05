
import React from 'react';
import { NewsItem } from '@/types';
import { Newspaper, ArrowUpRight, ArrowDownRight, Minus } from 'lucide-react';
import styles from '@/styles/components/SentimentCard.module.css';

interface Props {
  news: NewsItem[];
  loading: boolean;
}

export const SentimentCard: React.FC<Props> = ({ news, loading }) => {
  return (
    <div className={styles.card}>
      <div className={styles.header}>
        <h2 className={styles.title}>
          <Newspaper size={20} className="text-blue-600" />
          News Sentiment
        </h2>
        <span className={styles.badge}>Real-time</span>
      </div>

      {loading ? (
        <div className={styles.loading}>
            <div className={styles.loadingPlaceholder}></div>
            <div className={styles.loadingPlaceholder}></div>
            <div className={styles.loadingPlaceholder}></div>
        </div>
      ) : (
        <div className={styles.newsList}>
          {news.map((item, idx) => (
            <a 
                href={item.link} 
                target="_blank" 
                rel="noreferrer" 
                key={idx}
                className={styles.newsItem}
            >
              <div className={styles.newsHeader}>
                <h3 className={styles.newsTitle}>
                    {item.title}
                </h3>
              </div>
              
              <div style={{ display: 'flex', gap: '8px', margin: '8px 0' }}>
                 <SentimentBadge sentiment={item.sentiment} />
                 <DirectionBadge direction={item.direction} sentiment={item.sentiment} />
              </div>

              <div className={styles.newsMeta}>
                <span>{item.pub_date ? item.pub_date.slice(0, 16) : ''}</span>
                <span className="font-mono">Score: {item.score.toFixed(2)}</span>
              </div>
            </a>
          ))}
        </div>
      )}
    </div>
  );
};

const SentimentBadge = ({ sentiment }: { sentiment: string }) => {
    let styleClass = styles.neutral;
    let Icon = Minus;

    if (sentiment === 'Positive') {
        styleClass = styles.positive;
        Icon = ArrowUpRight;
    } else if (sentiment === 'Negative') {
        styleClass = styles.negative;
        Icon = ArrowDownRight;
    }

    return (
        <span className={`${styles.sentimentBadge} ${styleClass}`}>
            <Icon size={12} />
            {sentiment}
        </span>
    );
};

const DirectionBadge = ({ direction, sentiment }: { direction: string, sentiment: string }) => {
    let styleClass = styles.neutral;
    
    if (sentiment === 'Positive') styleClass = styles.positive;
    if (sentiment === 'Negative') styleClass = styles.negative;

    // Remove emoji from prop display if desired, or keep it. 
    // The backend sends "Bullish (Price Up 📈)"
    
    return (
        <span className={`${styles.sentimentBadge} ${styleClass}`} style={{ fontWeight: 500 }}>
           Impact: {direction || "Neutral"}
        </span>
    );
};
