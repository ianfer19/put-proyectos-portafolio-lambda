import boto3
import json

def get_table_info():
    table_name = 'iam-portafolio-projects-pdn'
    dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
    table = dynamodb.Table(table_name)
    
    try:
        print(f"--- Schema for table: {table_name} ---")
        print(json.dumps(table.key_schema, indent=2))
        print("---------------------------------------")
    except Exception as e:
        print(f"Error fetching schema: {e}")

if __name__ == '__main__':
    get_table_info()
