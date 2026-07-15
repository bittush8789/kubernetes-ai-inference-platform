import json
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import os

def train_model():
    print("Generating dummy data for Loan Approval Prediction...")
    # Generate dummy data
    import numpy as np
    np.random.seed(42)
    
    n_samples = 1000
    income = np.random.normal(50000, 15000, n_samples)
    credit_score = np.random.normal(650, 100, n_samples)
    loan_amount = np.random.normal(15000, 5000, n_samples)
    
    # 1 = Approved, 0 = Rejected
    # Logic: Higher income, higher credit score, lower loan amount -> Higher chance of approval
    score = (income / 10000) + (credit_score / 100) - (loan_amount / 5000)
    target = (score > 10).astype(int)
    
    X = pd.DataFrame({'income': income, 'credit_score': credit_score, 'loan_amount': loan_amount})
    y = target
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Training model...")
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train_scaled, y_train)
    
    y_pred = model.predict(X_test_scaled)
    acc = accuracy_score(y_test, y_pred)
    print(f"Model trained with accuracy: {acc:.4f}")
    
    os.makedirs(os.path.dirname(os.path.abspath(__file__)), exist_ok=True)
    
    joblib.dump(model, 'model.pkl')
    joblib.dump(scaler, 'scaler.pkl')
    
    metadata = {
        "model_type": "RandomForestClassifier",
        "version": "1.0.0",
        "features": ["income", "credit_score", "loan_amount"],
        "target": "loan_approval (1=Approved, 0=Rejected)",
        "accuracy": acc
    }
    
    with open('metadata.json', 'w') as f:
        json.dump(metadata, f, indent=4)
        
    print("Artifacts saved to model/ directory: model.pkl, scaler.pkl, metadata.json")

if __name__ == '__main__':
    train_model()
