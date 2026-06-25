import joblib
import os
import numpy as np
import pandas as pd
from typing import Dict, Any

class FraudModel:
    def __init__(self):
        self.base_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'ml')
        self.model_path = os.path.join(self.base_dir, 'fraud_classifier.pkl')
        self.feature_names_path = os.path.join(self.base_dir, 'feature_names.joblib')
        self.model = None
        self.features_order = None
        
    def load(self):
        if self.model is None:
            if os.path.exists(self.model_path):
                self.model = joblib.load(self.model_path)
                if os.path.exists(self.feature_names_path):
                    self.features_order = joblib.load(self.feature_names_path)
                else:
                    self.features_order = [
                        "likes", "comments", "reach", "engagement_rate", 
                        "followers_gained", "reach_like_ratio", "hashtag_count", 
                        "caption_length", "bio_risk_score", "is_viral"
                    ]
            else:
                print(f"Model file not found at {self.model_path}")
        return self.model

    def predict(self, features: Dict[str, Any]) -> Dict[str, Any]:
        """
        Predicts fraud probability and returns structured results.
        """
        model = self.load()
        if model is None:
            return {"fraud_probability": 0.5, "is_fraud": False, "error": "Model not loaded"}
            
        # Prepare input data in correct order
        input_data = [features.get(f, 0) for f in self.features_order]
        X = pd.DataFrame([input_data], columns=self.features_order)
        
        prob = model.predict_proba(X)[0][1] # Probability of class 1 (Fraud)
        is_fraud = bool(model.predict(X)[0])
        
        return {
            "fraud_probability": round(float(prob), 4),
            "is_fraud": is_fraud
        }

model_service = FraudModel()
