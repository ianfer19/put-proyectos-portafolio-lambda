import boto3
import os
from botocore.exceptions import ClientError


class ProjectRepository:
    _dynamodb = boto3.resource('dynamodb')
    _table_name = os.environ.get('iam-portafolio-projects-pdn', 'iam-portafolio-projects-pdn')  # Default or env var
    _table = _dynamodb.Table(_table_name)

    @classmethod
    def update_project(cls, project_id, project_name, update_data):
        """
        Actualiza un proyecto existente en DynamoDB.
        Construye dinamicamente la UpdateExpression basada en los campos proporcionados.
        """
        # Siempre actualizamos la marca de tiempo
        update_expression_parts = []
        expression_attribute_values = {}
        expression_attribute_names = {}

        update_expression_parts.append("#updatedAt = :updatedAt")
        expression_attribute_names["#updatedAt"] = "updatedAt"
        expression_attribute_values[":updatedAt"] = update_data.get("updatedAt")

        # Construir expresion de actualizacion dinamica
        for key, value in update_data.items():
            if key in ("updatedAt", "projectId", "name"):
                continue

            attr_name = f"#{key}"
            val_name = f":{key}"

            update_expression_parts.append(f"{attr_name} = {val_name}")
            expression_attribute_names[attr_name] = key
            expression_attribute_values[val_name] = value

        update_expression = "SET " + ", ".join(update_expression_parts)

        try:
            response = cls._table.update_item(
                Key={
                    "projectId": project_id,
                    "name": project_name
                },
                UpdateExpression=update_expression,
                ExpressionAttributeNames=expression_attribute_names,
                ExpressionAttributeValues=expression_attribute_values,
                ReturnValues="ALL_NEW"
            )
            return response.get('Attributes')
        except ClientError as e:
            print(f"Error updating item: {e}")
            raise e
