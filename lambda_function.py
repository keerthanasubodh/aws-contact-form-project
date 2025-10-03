import json
import boto3

# Replace with your DynamoDB table name
TABLE_NAME = "keerthanatable"

# Create DynamoDB resource
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table(TABLE_NAME)

def lambda_handler(event, context):
    # Safe check for httpMethod (avoid KeyError)
    httpmethod = event.get('httpMethod')
    if not httpmethod:
        return {
            "statusCode": 400,
            "headers": {"Access-Control-Allow-Origin": "*"},
            "body": json.dumps({"message": "Bad Request: missing httpMethod"})
        }

    # Handle CORS preflight request
    if httpmethod == 'OPTIONS':
        return {
            "statusCode": 200,
            "headers": {
                "Access-Control-Allow-Origin": "*",
                "Access-Control-Allow-Methods": "POST,OPTIONS",
                "Access-Control-Allow-Headers": "Content-Type"
            },
            "body": ""
        }

    # Handle POST request
    if httpmethod == 'POST':
        try:
            body = json.loads(event['body'])
            table.put_item(Item={
                'email': str(body['email']),   # Primary key as string
                'fname': body['fname'],
                'lname': body['lname'],
                'message': body['message']
            })
            return {
                "statusCode": 200,
                "headers": {
                    "Content-Type": "application/json",
                    "Access-Control-Allow-Origin": "*"
                },
                "body": json.dumps({"message": "Success"})
            }
        except Exception as e:
            return {
                "statusCode": 500,
                "headers": {"Access-Control-Allow-Origin": "*"},
                "body": json.dumps({"error": str(e)})
            }

    # Return Bad Request for other methods
    return {
        "statusCode": 400,
        "headers": {"Access-Control-Allow-Origin": "*"},
        "body": json.dumps({"message": "Bad Request"})
    }
