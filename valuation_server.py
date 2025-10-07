from flask import Flask, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)
model = joblib.load('asset_valuation.pkl')

@app.route('/valuate', methods=['POST'])
def valuate():
    data = request.json
    features = [
        data['location_code'],
        data['size_sqft'], 
        data['age_years'],
        data['condition_rating'],
        data['market_index']
    ]
    
    valuation = model.predict([features])[0]
    
    return jsonify({
        'estimated_value': round(valuation, 2),
        'currency': 'KES'
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
