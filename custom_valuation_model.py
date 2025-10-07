import pandas as pd
import numpy as np
from sklearn.linear_model import SGDRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
import joblib

class PropertyValuationSystem:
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
        self.property_type_mapping = {
            1: 'residential',
            2: 'commercial', 
            3: 'industrial'
        }
    
    def train_all_models(self, data_file):
        """Train all property type models from a single dataset"""
        df = pd.read_csv(data_file)
        
        for prop_code, prop_name in self.property_type_mapping.items():
            # Filter data for this property type
            filtered_df = df[df['property_type'] == prop_code]
            
            if len(filtered_df) < 5:
                print(f"Warning: Only {len(filtered_df)} {prop_name} samples - skipping")
                continue
            
            # Features (no property_type since we're filtering by it)
            X = filtered_df[['location_code', 'size_sqft', 'age_years', 'condition_rating', 'market_index']]
            y = filtered_df['final_valuation']
            
            # Split data
            if len(filtered_df) > 10:
                X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
            else:
                X_train, X_test, y_train, y_test = X, X, y, y  # Use all data for small datasets
            
            # Scale and train
            X_train_scaled = self.scalers[prop_name].fit_transform(X_train)
            self.models[prop_name].fit(X_train_scaled, y_train)
            
            # Evaluate
            X_test_scaled = self.scalers[prop_name].transform(X_test)
            predictions = self.models[prop_name].predict(X_test_scaled)
            mae = mean_absolute_error(y_test, predictions)
            r2 = r2_score(y_test, predictions)
            
            print(f"{prop_name.title()} Model - Samples: {len(filtered_df)}, Accuracy: {r2:.2f}, Error: ${mae:,.0f}")
            self.trained_models.add(prop_name)
        
        return self
    
    def predict(self, property_type, features):
        """Predict value using appropriate model"""
        prop_name = self.property_type_mapping.get(property_type)
        if not prop_name:
            raise Exception(f"Invalid property type: {property_type}")
        
        if prop_name not in self.trained_models:
            raise Exception(f"{prop_name.title()} model not trained yet")
        
        # Scale features and predict
        scaled_features = self.scalers[prop_name].transform([features])
        return self.models[prop_name].predict(scaled_features)[0]
    
    def save_models(self, base_filename):
        """Save all trained models"""
        for prop_name in self.trained_models:
            filename = f"{base_filename}_{prop_name}.pkl"
            joblib.dump({
                'model': self.models[prop_name], 
                'scaler': self.scalers[prop_name]
            }, filename)
        print(f"Saved {len(self.trained_models)} models")
    
    def load_models(self, base_filename):
        """Load all models"""
        for prop_name in ['residential', 'commercial', 'industrial']:
            try:
                filename = f"{base_filename}_{prop_name}.pkl"
                saved_data = joblib.load(filename)
                self.models[prop_name] = saved_data['model']
                self.scalers[prop_name] = saved_data['scaler']
                self.trained_models.add(prop_name)
            except FileNotFoundError:
                print(f"No saved {prop_name} model found")
        print(f"Loaded {len(self.trained_models)} models")

    def update_model(self, property_type, new_data_file):
        """Update specific model with new data"""
        prop_name = self.property_type_mapping.get(property_type)
        if not prop_name or prop_name not in self.trained_models:
            raise Exception(f"{prop_name} model not trained yet")
        
        df = pd.read_csv(new_data_file)
        filtered_df = df[df['property_type'] == property_type]
        
        if len(filtered_df) == 0:
            print(f"No {prop_name} data found in update file")
            return
        
        X = filtered_df[['location_code', 'size_sqft', 'age_years', 'condition_rating', 'market_index']]
        y = filtered_df['final_valuation']
        
        X_scaled = self.scalers[prop_name].transform(X)
        self.models[prop_name].partial_fit(X_scaled, y)
        
        print(f"{prop_name.title()} model updated with {len(filtered_df)} new samples")



# Usage Examples
if __name__ == "__main__":
    # Create the multi-model system
    valuation_system = PropertyValuationSystem()
    
    # Train all models at once from mixed dataset
    valuation_system.train_all_models('sample_mixed_training_data.csv')
    valuation_system.save_models('property_models')
    
    # Predict different property types
    try:
        # Residential house: [location, size, age, condition, market]
        house_value = valuation_system.predict(1, [2, 2000, 7, 8, 1.1])
        print(f"House Value: ${house_value:,.0f}")
        
        # Commercial office
        office_value = valuation_system.predict(2, [1, 5000, 10, 7, 1.0])
        print(f"Office Value: ${office_value:,.0f}")
        
        # Industrial warehouse
        warehouse_value = valuation_system.predict(3, [4, 50000, 8, 6, 0.9])
        print(f"Warehouse Value: ${warehouse_value:,.0f}")
        
    except Exception as e:
        print(f"Prediction error: {e}")
    
    # Update models with new data
    # valuation_system.update_model(1, 'new_residential_sales.csv')
    # valuation_system.update_model(2, 'new_commercial_sales.csv')
    
    # Property type codes:
    # 1 = Residential (house, condo, townhouse)
    # 2 = Commercial (office, retail, restaurant) 
    # 3 = Industrial (warehouse, factory, distribution center)

