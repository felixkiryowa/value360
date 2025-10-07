from universal_asset_valuation import UniversalAssetValuationSystem

def main():
    print("🏢 Universal Asset Valuation System Test")
    print("=" * 60)
    
    # Create the universal system
    system = UniversalAssetValuationSystem()
    
    # Show what each asset type needs
    print("\n📋 Required Features for Each Asset Type:")
    print("-" * 45)
    for asset_type in ['buildings', 'cars', 'land']:
        features = system.get_feature_info(asset_type)
        print(f"{asset_type.upper()}: {features}")
    
    print("\n🔧 Training Models...")
    print("-" * 30)
    
    try:
        # Train all three asset types
        system.train_asset_model('buildings', 'sample_building_data.csv')
        system.train_asset_model('cars', 'sample_car_data.csv') 
        system.train_asset_model('land', 'sample_land_data.csv')
        
        print("\n💾 Saving trained models...")
        system.save_models('universal_models')
        
        print("\n🎯 Testing Predictions:")
        print("-" * 30)
        
        # Test building valuation
        print("🏠 BUILDING VALUATION:")
        building_features = [1, 2000, 7, 8, 1.1]  # location, sqft, age, condition, market
        building_value = system.predict('buildings', building_features)
        print(f"   Input: Location=1, Size=2000sqft, Age=7yrs, Condition=8/10, Market=1.1")
        print(f"   Predicted Value: ${building_value:,.0f}")
        
        # Test car valuation  
        print("\n🚗 CAR VALUATION:")
        car_features = [1, 5, 2020, 25000, 8]  # make, model, year, mileage, condition
        car_value = system.predict('cars', car_features)
        print(f"   Input: Make=1, Model=5, Year=2020, Miles=25k, Condition=8/10")
        print(f"   Predicted Value: ${car_value:,.0f}")
        
        # Test land valuation
        print("\n🌾 LAND VALUATION:")
        land_features = [2, 3.0, 1, 1, 1.1]  # location, acres, zoning, utilities, market
        land_value = system.predict('land', land_features)
        print(f"   Input: Location=2, Size=3acres, Zoning=1, Utilities=Yes, Market=1.1")
        print(f"   Predicted Value: ${land_value:,.0f}")
        
        print("\n✅ SUCCESS: Universal system can evaluate all asset types!")
        print("   - Buildings: Real estate properties")
        print("   - Cars: Vehicles with make/model/year")
        print("   - Land: Raw land parcels")
        
        # Test incremental learning
        print("\n🔄 Testing Incremental Learning:")
        print("   (This would update models with new data)")
        print("   system.update_model('buildings', 'new_building_sales.csv')")
        print("   system.update_model('cars', 'new_car_sales.csv')")
        print("   system.update_model('land', 'new_land_sales.csv')")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Make sure all sample data files exist in the same directory")
    
    print("\n" + "=" * 60)
    print("🎉 Universal Asset Valuation System Complete!")

if __name__ == "__main__":
    main()