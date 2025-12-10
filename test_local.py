import sys
import json
from unittest.mock import MagicMock

# Mock boto3 before importing repository
sys.modules["boto3"] = MagicMock()

from lambda_function import lambda_handler


def test_lambda():
    print("--- Testing Lambda Locally ---")

    mock_table = MagicMock()
    mock_dynamodb = MagicMock()
    mock_dynamodb.Table.return_value = mock_table

    mock_table.update_item.return_value = {
        "Attributes": {
            "projectId": "123",
            "name": "Updated Project",
            "description": "Updated Description",
            "updatedAt": "1234567890",
        }
    }

    from repositories.project_repository import ProjectRepository

    ProjectRepository._dynamodb = mock_dynamodb
    ProjectRepository._table = mock_table

    event = {
        "pathParameters": {"id": "123"},
        "body": json.dumps(
            {
                "name": "Updated Project",
                "description": "Updated Description",
                "imageUrl": "https://s3.amazonaws.com/bucket/image.jpg",
            }
        ),
    }

    print("\nTest Case 1: Valid Update")
    response = lambda_handler(event, None)
    print(f"Status Code: {response['statusCode']}")
    print(f"Body: {response['body']}")

    expected_key = {"projectId": "123", "name": "Updated Project"}
    _, kwargs = mock_table.update_item.call_args
    assert kwargs["Key"] == expected_key, "Key does not match table schema"

    # Missing project id
    event_missing_id = {
        "body": json.dumps(
            {
                "name": "No ID"
            }
        )
    }

    print("\nTest Case 2: Missing Project ID")
    response_missing = lambda_handler(event_missing_id, None)
    print(f"Status Code: {response_missing['statusCode']}")

    if response_missing["statusCode"] == 400:
        print("Handled missing ID correctly")
    else:
        print("Failed to handle missing ID")


if __name__ == "__main__":
    test_lambda()
