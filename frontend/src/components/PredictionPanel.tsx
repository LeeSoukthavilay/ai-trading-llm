
import React from 'react';
import { PredictionResult } from '@/types';
import { BrainCircuit, Loader2 } from 'lucide-react';
import styles from '@/styles/components/PredictionPanel.module.css';

interface Props {
    prediction: PredictionResult | null;
    loading: boolean;
    onTrain: () => void;
}

export const PredictionPanel: React.FC<Props> = ({ prediction, loading, onTrain }) => {
    return (
        <div className={styles.panel}>
            <div className={styles.iconWrapper}>
                <BrainCircuit size={40} className="text-yellow-400" />
            </div>
            
            <h2 className={styles.title}>AI Market Forecast</h2>
            <p style={{ color: '#94a3b8' }}>Next Day Price Prediction (GC=F)</p>

            <div className={styles.priceDisplay}>
                <div className={styles.label}>Predicted Price</div>
                <div className={styles.price}>
                    {prediction ? prediction.predicted_price.toFixed(2) : '---.--'}
                    <span className={styles.currency}>USD</span>
                </div>
            </div>

            <button 
                onClick={onTrain} 
                disabled={loading}
                className={`${styles.button} ${loading ? styles.buttonDisabled : ''}`}
            >
                {loading ? (
                    <span style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', gap: '8px' }}>
                        <Loader2 className="animate-spin" size={20} /> Processing...
                    </span>
                ) : (
                    "Train Model & Predict"
                )}
            </button>

            <p className={styles.disclaimer}>
                * Model uses historical data & USD correlation. Investments are subject to risk.
            </p>
        </div>
    );
};
