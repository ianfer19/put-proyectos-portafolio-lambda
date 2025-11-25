import sys
import os
import json
from unittest.mock import MagicMock

# Mock boto3 before importing repository
sys.modules['boto3'] = MagicMock()

# Import lambda function
from lambda_function import lambda_handler

def test_lambda():
    print("--- Testing Lambda Locally ---")

    # Mock DynamoDB Table
    mock_table = MagicMock()
    mock_dynamodb = MagicMock()
    mock_dynamodb.Table.return_value = mock_table
    
    # Setup the mock to return a success response
    mock_table.update_item.return_value = {
        'Attributes': {
            'projectId': '123',
            'name': 'Updated Project',
            'description': 'Updated Description',
            'updatedAt': '1234567890'
        }
    }

    # Inject mock into repository
    from repositories.project_repository import ProjectRepository
    ProjectRepository._dynamodb = mock_dynamodb
    ProjectRepository._table = mock_table

    # Test Case 1: Valid Update
    event = {
        "pathParameters": {"id": "123"},
        "body": json.dumps({
            "name": "Updated Project",
            "description": "Updated Description",
            "imageUrl": "https://s3.amazonaws.com/bucket/image.jpg"
        })
    }
    
    print("\nTest Case 1: Valid Update")
    response = lambda_handler(event, None)
    print(f"Status Code: {response['statusCode']}")
    print(f"Body: {response['body']}")
    
    if response['statusCode'] == 200:
        print("✅ Success")
    else:
        print("❌ Failed")

    # Test Case 2: Missing Project ID
    event_missing_id = {
        "body": json.dumps({
            "name": "No ID"
        })
    }
    
    print("\nTest Case 2: Missing Project ID")
    response_missing = lambda_handler(event_missing_id, None)
    print(f"Status Code: {response_missing['statusCode']}")
    
    if response_missing['statusCode'] == 400:
        print("✅ Correctly handled missing ID")
    else:
        print("❌ Failed to handle missing ID")

if __name__ == "__main__":
    test_lambda()
