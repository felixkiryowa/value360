import pandas as pd
import numpy as np
from sklearn.linear_model import SGDRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, r2_score
import joblib

class MultiPropertyValuationSystem:
    def __init__(self):
        self.models = {
            'residential': SGDRegressor(random_state=42, learning_rate='adaptive', eta0=0.01),
            'commercial': SGDRegressor(random_state=42, learning_rate='adaptive', eta0=0.01),
            'industrial': SGDRegressor(random_state=42, learning_rate='adaptive', eta0=0.01)
        }
        self.scalers = {
            'residential': StandardScaler(),
            'commercial': StandardScaler(), 
            'industrial': StandardScaler()
        }
        self.trained_models = set()
    
    def train_property_type(self, property_type, data_file):
        df = pd.read_csv(data_file)
        
        # Filter data for specific property type
        type_mapping = {'residential': 1, 'commercial': 2, 'industrial': 3}
        filtered_df = df[df['property_type'] == type_mapping[property_type]]
        
        if len(filtered_df) < 10:
            raise Exception(f"Not enough {property_type} data (need at least 10 samples)")
        
        # Features (no property_type needed since we're filtering)
        X = filtered_df[['location_code', 'size_sqft', 'age_years', 'condition_rating', 'market_index']]
        y = filtered_df['final_valuation']
        
        # Scale and train
        X_scaled = self.scalers[property_type].fit_transform(X)
        self.models[property_type].fit(X_scaled, y)
        
        # Evaluate
        predictions = self.models[property_type].predict(X_scaled)
        mae = mean_absolute_error(y, predictions)
        r2 = r2_score(y, predictions)
        
        print(f"{property_type.title()} Model - Accuracy: {r2:.2f}, Error: ${mae:,.0f}")
        self.trained_models.add(property_type)
    
    def predict(self, property_type, features):
        if property_type not in self.trained_models:
            raise Exception(f"{property_type} model not trained yet")
        
        # Scale features and predict
        scaled_features = self.scalers[property_type].transform([features])
        return self.models[property_type].predict(scaled_features)[0]
    
    def update_model(self, property_type, new_data_file):
        if property_type not in self.trained_models:
            raise Exception(f"{property_type} model not trained yet")
        
        df = pd.read_csv(new_data_file)
        type_mapping = {'residential': 1, 'commercial': 2, 'industrial': 3}
        filtered_df = df[df['property_type'] == type_mapping[property_type]]
        
        X = filtered_df[['location_code', 'size_sqft', 'age_years', 'condition_rating', 'market_index']]
        y = filtered_df['final_valuation']
        
        X_scaled = self.scalers[property_type].transform(X)
        self.models[property_type].partial_fit(X_scaled, y)
        
        print(f"{property_type.title()} model updated with {len(filtered_df)} new samples")

# Usage Example
system = MultiPropertyValuationSystem()

# Train each model separately
system.train_property_type('residential', 'sample_mixed_training_data.csv')
system.train_property_type('commercial', 'sample_mixed_training_data.csv') 
system.train_property_type('industrial', 'sample_mixed_training_data.csv')

# Predict with appropriate model
house_value = system.predict('residential', [2, 2000, 7, 8, 1.1])
office_value = system.predict('commercial', [1, 5000, 10, 7, 1.0])
warehouse_value = system.predict('industrial', [4, 50000, 8, 6, 0.9])

print(f"House: ${house_value:,.0f}")
print(f"Office: ${office_value:,.0f}")  
print(f"Warehouse: ${warehouse_value:,.0f}")