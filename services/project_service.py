import time
from repositories.project_repository import ProjectRepository

class ProjectService:

    @staticmethod
    def update_project(project_id: str, payload: dict):
        """
        Actualiza un proyecto.
        """
        if not project_id:
            raise ValueError("El project_id es obligatorio.")

        # Preparar datos para actualización
        timestamp = str(int(time.time()))
        
        update_data = {
            "updatedAt": timestamp
        }

        # Campos permitidos para actualizar
        allowed_fields = [
            "name", "description", "imageUrl", "repoUrl", "demoUrl", "skills"
        ]

        for field in allowed_fields:
            if field in payload:
                update_data[field] = payload[field]

        # Si hay skills, actualizar también skillsIds
        if "skills" in payload:
            skills = payload["skills"]
            skills_ids = [s["skillId"] for s in skills if "skillId" in s]
            update_data["skillsIds"] = skills_ids

        # Llamar al repositorio
        updated_item = ProjectRepository.update_project(project_id, update_data)
        return updated_item
