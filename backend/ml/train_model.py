import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
import joblib
import os
import sys

# Add parent directory to path to import services
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from services.feature_engineering import extract_features

def train_model():
    dataset_path = "data/dataset/instagram analytics_26.csv"
    if not os.path.exists(dataset_path):
        print(f"Dataset not found at {dataset_path}")
        return

    print(f"Loading dataset: {dataset_path}")
    df = pd.read_csv(dataset_path)
    
    # Process features
    print("Extracting features from dataset records...")
    feature_list = []
    labels = []
    
    for _, row in df.iterrows():
        # Prepare raw data format for extract_features
        raw_data = {
            "metrics": row.to_dict(),
            "biography": "", # Placeholder
            "benchmarks": {"avg_engagement": 5.0} # Default baseline
        }
        
        features = extract_features(raw_data)
        feature_list.append(features)
        
        # Define a heuristic label for training (Fraud vs Non-Fraud)
        # Risk indicators: Extremely high like/reach ratio OR extremely low ER quality
        is_suspicious = 0
        if features.get('reach_like_ratio', 0) > 0.7 or features.get('er_quality', 1.0) < 0.2:
            is_suspicious = 1
        labels.append(is_suspicious)
        
    X = pd.DataFrame(feature_list)
    y = np.array(labels)
    
    # Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Train
    print(f"Training Random Forest on {len(X)} records...")
    model = RandomForestClassifier(n_estimators=100, random_state=42, class_weight='balanced')
    model.fit(X_train, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test)
    print("\nModel Performance Report:")
    print(classification_report(y_test, y_pred))
    
    # Save model
    os.makedirs("ml", exist_ok=True)
    model_path = "ml/fraud_classifier.pkl"
    joblib.dump(model, model_path)
    print(f"✅ Model saved to {model_path}")
    
    # Save feature names
    feature_names_path = "ml/feature_names.joblib"
    joblib.dump(list(X.columns), feature_names_path)
    print(f"✅ Feature names saved to {feature_names_path}")

if __name__ == "__main__":
    train_model()
