import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
import joblib
import os

def train():
    # Load training data
    data = pd.read_csv('/opt/ml/input/data/training/asset_data.csv')
    
    # Features: location, size, age, condition, market_indicators
    X = data[['location_score', 'size_sqft', 'age_years', 'condition_rating', 'market_index']]
    y = data['valuation_amount']
    
    # Train model
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X, y)
    
    # Save model
    joblib.dump(model, '/opt/ml/model/model.joblib')

if __name__ == '__main__':
    train()
