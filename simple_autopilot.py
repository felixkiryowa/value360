import boto3

# Just 10 lines to build your entire ML pipeline
sagemaker = boto3.client('sagemaker')

# Upload your CSV data to S3, then run this:
response = sagemaker.create_auto_ml_job(
    AutoMLJobName='asset-valuation-job',
    InputDataConfig=[{
        'DataSource': {'S3DataSource': {
            'S3DataType': 'S3Prefix',
            'S3Uri': 's3://your-bucket/asset_data.csv'
        }},
        'TargetAttributeName': 'valuation_amount'
    }],
    OutputDataConfig={'S3OutputPath': 's3://your-bucket/output/'},
    RoleArn='arn:aws:iam::account:role/SageMakerRole'
)

print("AutoML job started - SageMaker will build the best model automatically")
