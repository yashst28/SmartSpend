import pandas as pd
from sklearn.ensemble import IsolationForest
import numpy as np

class AnomalyDetector:
    def __init__(self):
        # contamination represents the expected proportion of anomalies
        self.model = IsolationForest(contamination=0.01, random_state=42)
        self.is_trained = False

    def train(self, data: pd.DataFrame):
        if not data.empty:
            self.model.fit(data)
            self.is_trained = True

    def predict(self, amount: float) -> bool:
        """
        Predicts if a single transaction is an anomaly.
        Returns True if it's an anomaly, False otherwise.
        """
        if not self.is_trained:
            # Fallback if not trained: Just log a warning or return false
            # We'll use a hardcoded threshold fallback for demo purposes
            return False

        # Prepare feature array
        features = np.array([[amount]])
        
        # Isolation Forest returns -1 for outliers and 1 for inliers
        prediction = self.model.predict(features)
        
        return prediction[0] == -1

anomaly_detector = AnomalyDetector()

# Dummy training for demonstration to make the model usable immediately
dummy_data = pd.DataFrame({'amount': np.random.normal(50, 20, 1000).tolist() + [15000, 20000]})
anomaly_detector.train(dummy_data[['amount']])
