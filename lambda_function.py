import json
def lambda_handler(event, context):
    message = "Hello from GitHub Actions! Version 1"     
    return {
        "statusCode": 200,
        "body": json.dumps({"message": message})
    }
