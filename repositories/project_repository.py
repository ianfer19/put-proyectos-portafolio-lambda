import boto3
import os
from botocore.exceptions import ClientError

class ProjectRepository:
    _dynamodb = boto3.resource('dynamodb')
    _table_name = os.environ.get('iam-portafolio-projects-pdn', 'iam-portafolio-projects-pdn') # Default or env var
    _table = _dynamodb.Table(_table_name)

    @classmethod
    def update_project(cls, project_id, update_data):
        """
        Actualiza un proyecto existente en DynamoDB.
        Construye dinámicamente la UpdateExpression basada en los campos proporcionados.
        """
        update_expression = "SET updated_at = :updated_at"
        expression_attribute_values = {
            ":updated_at": update_data.get("updatedAt")
        }
        expression_attribute_names = {}

        # Construir expresión de actualización dinámica
        for key, value in update_data.items():
            if key == "projectId" or key == "updatedAt":
                continue
            
            # Manejar palabras reservadas de DynamoDB si es necesario (ej. 'name', 'url')
            # Aquí usamos #key para nombres de atributos para evitar conflictos
            attr_name = f"#{key}"
            val_name = f":{key}"
            
            update_expression += f", {attr_name} = {val_name}"
            expression_attribute_names[attr_name] = key
            expression_attribute_values[val_name] = value

        try:
            response = cls._table.update_item(
                Key={'projectId': project_id},
                UpdateExpression=update_expression,
                ExpressionAttributeNames=expression_attribute_names,
                ExpressionAttributeValues=expression_attribute_values,
                ReturnValues="ALL_NEW"
            )
            return response.get('Attributes')
        except ClientError as e:
            print(f"Error updating item: {e}")
            raise e
