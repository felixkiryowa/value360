from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from universal_asset_valuation import UniversalAssetValuationSystem
import os

app = Flask(__name__)
CORS(app)

# Initialize the valuation system
system = UniversalAssetValuationSystem()

# Load models on startup
try:
    system.load_models('universal_models')
    print("✅ Models loaded successfully")
except:
    print("⚠️ No pre-trained models found. Train models first.")

@app.route('/')
def home():
    """Serve the main page"""
    return render_template('index.html')

@app.route('/api/predict', methods=['POST'])
def predict():
    """API endpoint for predictions"""
    try:
        data = request.json
        asset_type = data['asset_type']
        features = data['features']
        
        prediction = system.predict(asset_type, features)
        
        return jsonify({
            'success': True,
            'prediction': round(prediction, 2),
            'formatted_prediction': f"${prediction:,.0f}"
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/api/features/<asset_type>')
def get_features(asset_type):
    """Get required features for asset type"""
    try:
        features = system.get_feature_info(asset_type)
        return jsonify({
            'success': True,
            'features': features
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/api/train', methods=['POST'])
def train_models():
    """Train all models"""
    try:
        system.train_asset_model('buildings', 'sample_building_data.csv')
        system.train_asset_model('cars', 'sample_car_data.csv')
        system.train_asset_model('land', 'sample_land_data.csv')
        system.save_models('universal_models')
        
        return jsonify({
            'success': True,
            'message': 'All models trained successfully'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/status')
def model_status():
    """Get model training status"""
    return jsonify({
        'trained_assets': list(system.trained_assets),
        'available_assets': ['buildings', 'cars', 'land']
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)