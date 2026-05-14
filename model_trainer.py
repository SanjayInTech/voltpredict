import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, r2_score
import joblib
import os

def train_model():
    # Load data
    if not os.path.exists('electricity_data_india.csv'):
        print("Data file not found. Run data_generator.py first.")
        return

    df = pd.read_csv('electricity_data_india.csv')
    
    # Features and target
    X = df[['Usage_kWh', 'Temperature', 'Num_Appliances']]
    y = df['Bill_Amount_INR']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train model
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train_scaled, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test_scaled)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    print(f"Model Training Complete.")
    print(f"Mean Absolute Error: ${mae:.2f}")
    print(f"R2 Score: {r2:.4f}")
    
    # Save model and scaler
    joblib.dump(model, 'model.pkl')
    joblib.dump(scaler, 'scaler.pkl')
    print("Model and scaler saved as model.pkl and scaler.pkl")

if __name__ == "__main__":
    train_model()
