import json
import boto3
from flask import Flask, request, jsonify

app = Flask(__name__)
sagemaker_runtime = boto3.client('sagemaker-runtime')

@app.route('/valuate', methods=['POST'])
def valuate_asset():
    data = request.json
    
    # Extract asset features
    features = [
        data['location_score'],
        data['size_sqft'], 
        data['age_years'],
        data['condition_rating'],
        data['market_index']
    ]
    
    # Call SageMaker endpoint
    response = sagemaker_runtime.invoke_endpoint(
        EndpointName='asset-valuation-endpoint',
        ContentType='application/json',
        Body=json.dumps([features])
    )
    
    result = json.loads(response['Body'].read())
    
    return jsonify({
        'asset_id': data['asset_id'],
        'estimated_value': result[0],
        'confidence_score': 0.85,
        'valuation_date': '2025-10-02'
    })

if __name__ == '__main__':
    app.run(debug=True)
