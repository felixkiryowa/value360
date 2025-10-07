import pandas as pd
import numpy as np
from sklearn.linear_model import SGDRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
import joblib

class UniversalAssetValuationSystem:
    def __init__(self):
        self.models = {}
        self.scalers = {}
        self.trained_assets = set()
        
        # Define features for each asset type
        self.asset_features = {
            'buildings': ['location_code', 'size_sqft', 'age_years', 'condition_rating', 'market_index'],
            'cars': ['make_code', 'model_code', 'year', 'mileage', 'condition_rating'],
            'land': ['location_code', 'size_acres', 'zoning_code', 'utilities_available', 'market_index']
        }
    
    def train_asset_model(self, asset_type, data_file):
        """Train model for specific asset type"""
        if asset_type not in self.asset_features:
            raise Exception(f"Unsupported asset type: {asset_type}")
        
        # Load data
        df = pd.read_csv(data_file)
        
        # Get features for this asset type
        feature_columns = self.asset_features[asset_type]
        X = df[feature_columns]
        y = df['final_valuation']
        
        if len(df) < 5:
            raise Exception(f"Need at least 5 samples for {asset_type}")
        
        # Initialize model and scaler for this asset type
        self.models[asset_type] = SGDRegressor(random_state=42, learning_rate='adaptive', eta0=0.01)
        self.scalers[asset_type] = StandardScaler()
        
        # Split data if enough samples
        if len(df) > 10:
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        else:
            X_train, X_test, y_train, y_test = X, X, y, y
        
        # Scale and train
        X_train_scaled = self.scalers[asset_type].fit_transform(X_train)
        self.models[asset_type].fit(X_train_scaled, y_train)
        
        # Evaluate
        X_test_scaled = self.scalers[asset_type].transform(X_test)
        predictions = self.models[asset_type].predict(X_test_scaled)
        mae = mean_absolute_error(y_test, predictions)
        r2 = r2_score(y_test, predictions)
        
        print(f"{asset_type.title()} Model - Samples: {len(df)}, Accuracy: {r2:.2f}, Error: ${mae:,.0f}")
        self.trained_assets.add(asset_type)
        return self
    
    def predict(self, asset_type, features):
        """Predict asset value"""
        if asset_type not in self.trained_assets:
            raise Exception(f"{asset_type} model not trained yet")
        
        # Validate feature count
        expected_features = len(self.asset_features[asset_type])
        if len(features) != expected_features:
            raise Exception(f"{asset_type} needs {expected_features} features: {self.asset_features[asset_type]}")
        
        # Scale and predict
        scaled_features = self.scalers[asset_type].transform([features])
        return self.models[asset_type].predict(scaled_features)[0]
    
    def update_model(self, asset_type, new_data_file):
        """Update model with new data"""
        if asset_type not in self.trained_assets:
            raise Exception(f"{asset_type} model not trained yet")
        
        df = pd.read_csv(new_data_file)
        feature_columns = self.asset_features[asset_type]
        X = df[feature_columns]
        y = df['final_valuation']
        
        X_scaled = self.scalers[asset_type].transform(X)
        self.models[asset_type].partial_fit(X_scaled, y)
        
        print(f"{asset_type.title()} model updated with {len(df)} new samples")
    
    def save_models(self, base_filename):
        """Save all trained models"""
        for asset_type in self.trained_assets:
            filename = f"{base_filename}_{asset_type}.pkl"
            joblib.dump({
                'model': self.models[asset_type],
                'scaler': self.scalers[asset_type],
                'features': self.asset_features[asset_type]
            }, filename)
        print(f"Saved {len(self.trained_assets)} asset models")
    
    def load_models(self, base_filename):
        """Load saved models"""
        for asset_type in ['buildings', 'cars', 'land']:
            try:
                filename = f"{base_filename}_{asset_type}.pkl"
                saved_data = joblib.load(filename)
                self.models[asset_type] = saved_data['model']
                self.scalers[asset_type] = saved_data['scaler']
                self.trained_assets.add(asset_type)
            except FileNotFoundError:
                print(f"No saved {asset_type} model found")
        print(f"Loaded {len(self.trained_assets)} asset models")
    
    def get_feature_info(self, asset_type):
        """Get feature information for asset type"""
        if asset_type in self.asset_features:
            return self.asset_features[asset_type]
        else:
            return "Supported asset types: buildings, cars, land"

# Usage Examples
if __name__ == "__main__":
    system = UniversalAssetValuationSystem()
    
    print("Universal Asset Valuation System")
    print("=" * 40)
    
    # Show required features for each asset type
    print("\nRequired Features:")
    for asset_type in ['buildings', 'cars', 'land']:
        features = system.get_feature_info(asset_type)
        print(f"{asset_type.title()}: {features}")
    
    # Example training (you would use your actual data files)
    try:
        # Train building model
        # system.train_asset_model('buildings', 'building_data.csv')
        
        # Train car model  
        # system.train_asset_model('cars', 'car_data.csv')
        
        # Train land model
        # system.train_asset_model('land', 'land_data.csv')
        
        # Example predictions:
        print("\nExample Usage:")
        print("# Building: [location, sqft, age, condition, market]")
        print("building_value = system.predict('buildings', [1, 2000, 7, 8, 1.1])")
        
        print("\n# Car: [make, model, year, mileage, condition]") 
        print("car_value = system.predict('cars', [1, 5, 2020, 25000, 8])")
        
        print("\n# Land: [location, acres, zoning, utilities, market]")
        print("land_value = system.predict('land', [2, 5.5, 1, 1, 1.0])")
        
    except Exception as e:
        print(f"Note: {e}")
        print("Create your training data files first!")