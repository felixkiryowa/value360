from universal_asset_valuation import UniversalAssetValuationSystem

# Create the universal system
system = UniversalAssetValuationSystem()

print("Training Universal Asset Valuation Models...")
print("=" * 50)

# Train all three asset types
system.train_asset_model('buildings', 'sample_building_data.csv')
system.train_asset_model('cars', 'sample_car_data.csv') 
system.train_asset_model('land', 'sample_land_data.csv')

print("\nSaving models...")
system.save_models('universal_models')

print("\nTesting Predictions:")
print("=" * 30)

# Test building valuation
building_features = [1, 2000, 7, 8, 1.1]  # location, sqft, age, condition, market
building_value = system.predict('buildings', building_features)
print(f"Building Value: ${building_value:,.0f}")
print(f"Features used: {system.get_feature_info('buildings')}")

# Test car valuation  
car_features = [1, 5, 2020, 25000, 8]  # make, model, year, mileage, condition
car_value = system.predict('cars', car_features)
print(f"\nCar Value: ${car_value:,.0f}")
print(f"Features used: {system.get_feature_info('cars')}")

# Test land valuation
land_features = [2, 3.0, 1, 1, 1.1]  # location, acres, zoning, utilities, market
land_value = system.predict('land', land_features)
print(f"\nLand Value: ${land_value:,.0f}")
print(f"Features used: {system.get_feature_info('land')}")

print("\n" + "=" * 50)
print("SUCCESS: Universal system can evaluate all asset types!")