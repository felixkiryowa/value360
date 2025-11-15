import streamlit as st
import pandas as pd
from universal_asset_valuation import UniversalAssetValuationSystem
import os

# Page config
st.set_page_config(
    page_title="Universal Asset Valuation",
    page_icon="💰",
    layout="wide"
)

# Initialize session state
if 'system' not in st.session_state:
    st.session_state.system = UniversalAssetValuationSystem()
    st.session_state.models_loaded = False

st.title("💰 Universal Asset Valuation System")
st.markdown("Get instant valuations for **Buildings**, **Cars**, and **Land**")

# Sidebar for model management
st.sidebar.header("🔧 Model Management")

# Load models if available
if st.sidebar.button("Load Trained Models"):
    try:
        st.session_state.system.load_models('universal_models')
        st.session_state.models_loaded = True
        st.sidebar.success("Models loaded successfully!")
    except Exception as e:
        st.sidebar.error(f"Error loading models: {e}")

# Train models
if st.sidebar.button("Train All Models"):
    try:
        with st.spinner("Training models..."):
            st.session_state.system.train_asset_model('buildings', 'sample_building_data.csv')
            st.session_state.system.train_asset_model('cars', 'sample_car_data.csv')
            st.session_state.system.train_asset_model('land', 'sample_land_data.csv')
            st.session_state.system.save_models('universal_models')
            st.session_state.models_loaded = True
        st.sidebar.success("All models trained and saved!")
    except Exception as e:
        st.sidebar.error(f"Training error: {e}")

# Show model status
st.sidebar.markdown("### Model Status")
if hasattr(st.session_state.system, 'trained_assets'):
    for asset in ['buildings', 'cars', 'land']:
        status = "✅" if asset in st.session_state.system.trained_assets else "❌"
        st.sidebar.markdown(f"{status} {asset.title()}")

# Main content
if st.session_state.models_loaded:
    # Asset type selection
    asset_type = st.selectbox(
        "Select Asset Type",
        ["buildings", "cars", "land"],
        format_func=lambda x: x.title()
    )
    
    st.markdown(f"### {asset_type.title()} Valuation")
    
    # Dynamic form based on asset type
    if asset_type == "buildings":
        st.markdown("**Required Features:** Location, Size (sqft), Age (years), Condition (1-10), Market Index")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            location = st.selectbox("Location", [1, 2, 3], format_func=lambda x: ["Downtown", "Suburban", "Rural"][x-1])
            size_sqft = st.number_input("Size (sqft)", min_value=100, max_value=100000, value=2000)
        with col2:
            age_years = st.number_input("Age (years)", min_value=0, max_value=100, value=7)
            condition = st.slider("Condition Rating", 1, 10, 8)
        with col3:
            market_index = st.number_input("Market Index", min_value=0.5, max_value=2.0, value=1.1, step=0.1)
        
        features = [location, size_sqft, age_years, condition, market_index]
        
    elif asset_type == "cars":
        st.markdown("**Required Features:** Make, Model, Year, Mileage, Condition (1-10)")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            make = st.selectbox("Make", [1, 2, 3, 4], format_func=lambda x: ["Toyota", "Honda", "Ford", "BMW"][x-1])
            model = st.selectbox("Model", [1, 2, 3, 4, 5, 6, 7, 8])
        with col2:
            year = st.number_input("Year", min_value=2000, max_value=2024, value=2020)
            mileage = st.number_input("Mileage", min_value=0, max_value=300000, value=25000)
        with col3:
            condition = st.slider("Condition Rating", 1, 10, 8)
        
        features = [make, model, year, mileage, condition]
        
    else:  # land
        st.markdown("**Required Features:** Location, Size (acres), Zoning, Utilities, Market Index")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            location = st.selectbox("Location", [1, 2, 3, 4], format_func=lambda x: ["Urban", "Suburban", "Rural", "Agricultural"][x-1])
            size_acres = st.number_input("Size (acres)", min_value=0.1, max_value=1000.0, value=3.0, step=0.1)
        with col2:
            zoning = st.selectbox("Zoning", [1, 2, 3, 4], format_func=lambda x: ["Residential", "Commercial", "Industrial", "Agricultural"][x-1])
            utilities = st.selectbox("Utilities Available", [0, 1], format_func=lambda x: ["No", "Yes"][x])
        with col3:
            market_index = st.number_input("Market Index", min_value=0.5, max_value=2.0, value=1.1, step=0.1)
        
        features = [location, size_acres, zoning, utilities, market_index]
    
    # Prediction
    if st.button("💰 Get Valuation", type="primary"):
        try:
            prediction = st.session_state.system.predict(asset_type, features)
            
            st.success(f"## Estimated Value: ${prediction:,.0f}")
            
            # Show input summary
            feature_names = st.session_state.system.get_feature_info(asset_type)
            st.markdown("### Input Summary")
            for name, value in zip(feature_names, features):
                st.markdown(f"- **{name.replace('_', ' ').title()}**: {value}")
                
        except Exception as e:
            st.error(f"Prediction error: {e}")
    
    # Sample data viewer
    with st.expander("📊 View Sample Training Data"):
        try:
            if asset_type == "buildings":
                df = pd.read_csv('sample_building_data.csv')
            elif asset_type == "cars":
                df = pd.read_csv('sample_car_data.csv')
            else:
                df = pd.read_csv('sample_land_data.csv')
            
            st.dataframe(df)
        except Exception as e:
            st.error(f"Could not load sample data: {e}")

else:
    st.warning("⚠️ Please train or load models first using the sidebar.")
    st.markdown("""
    ### Getting Started:
    1. Click **"Train All Models"** in the sidebar to train on sample data
    2. Or click **"Load Trained Models"** if you have pre-trained models
    3. Select an asset type and enter values to get valuations
    
    ### Sample Data Available:
    - **Buildings**: 10 property samples
    - **Cars**: 10 vehicle samples  
    - **Land**: 10 land parcel samples
    """)

# Footer
st.markdown("---")
st.markdown("Built with ❤️ using Streamlit and scikit-learn")