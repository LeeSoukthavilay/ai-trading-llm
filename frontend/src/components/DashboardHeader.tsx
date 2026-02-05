
import React from 'react';
import { TrendingUp } from 'lucide-react';
import styles from '@/styles/components/DashboardHeader.module.css';

export const DashboardHeader = () => {
  return (
    <header className={styles.header}>
      <div className={styles.container}>
        <div className={styles.brand}>
            <div className={styles.logoBox}>
                <TrendingUp size={24} color="black" />
            </div>
            <div>
                <h1 className={styles.title}>
                    AI Gold Prediction
                </h1>
                <p className={styles.subtitle}>Powered by LSTM & Sentiment Analysis</p>
            </div>
        </div>
        <nav>
          <ul className={styles.nav}>
            <li className={styles.navItem}>Dashboard</li>
            <li className={styles.navItem}>Market Analysis</li>
            <li className={styles.navItem}>Settings</li>
          </ul>
        </nav>
      </div>
    </header>
  );
};
