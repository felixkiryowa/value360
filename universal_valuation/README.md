# Universal Asset Valuation System

This system can evaluate **three different asset types** with their own specialized features:

## Asset Types Supported

### 1. Buildings
**Features**: `[location_code, size_sqft, age_years, condition_rating, market_index]`
- **location_code**: Area code (1=downtown, 2=suburban, 3=rural)
- **size_sqft**: Building size in square feet
- **age_years**: Age of building in years
- **condition_rating**: Condition score (1-10 scale)
- **market_index**: Market multiplier (1.0=normal, >1.0=hot market)

### 2. Cars
**Features**: `[make_code, model_code, year, mileage, condition_rating]`
- **make_code**: Car manufacturer (1=Toyota, 2=Honda, 3=Ford, 4=BMW, etc.)
- **model_code**: Model within make (1=Camry, 2=Accord, 3=F150, etc.)
- **year**: Manufacturing year
- **mileage**: Total miles driven
- **condition_rating**: Vehicle condition (1-10 scale)

### 3. Land
**Features**: `[location_code, size_acres, zoning_code, utilities_available, market_index]`
- **location_code**: Area code (1=urban, 2=suburban, 3=rural, 4=agricultural)
- **size_acres**: Land size in acres
- **zoning_code**: Zoning type (1=residential, 2=commercial, 3=industrial, 4=agricultural)
- **utilities_available**: Has utilities (1=yes, 0=no)
- **market_index**: Market multiplier

## Usage

```python
from universal_asset_valuation import UniversalAssetValuationSystem

# Create system
system = UniversalAssetValuationSystem()

# Train models
system.train_asset_model('buildings', 'building_data.csv')
system.train_asset_model('cars', 'car_data.csv')
system.train_asset_model('land', 'land_data.csv')

# Make predictions
building_value = system.predict('buildings', [1, 2000, 7, 8, 1.1])
car_value = system.predict('cars', [1, 5, 2020, 25000, 8])
land_value = system.predict('land', [2, 3.0, 1, 1, 1.1])

# Save/load models
system.save_models('my_models')
system.load_models('my_models')
```

## Key Benefits

- **Specialized Models**: Each asset type has its own model with relevant features
- **High Accuracy**: No feature conflicts between different asset types
- **Incremental Learning**: Update models with new data using `partial_fit()`
- **Easy to Extend**: Add new asset types by defining their features

## Run the Test

```bash
python test_system.py
```