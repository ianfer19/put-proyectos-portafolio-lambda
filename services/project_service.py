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

        project_name = payload.get("name")
        if not project_name:
            raise ValueError("El nombre (name) es obligatorio porque es parte de la llave primaria.")

        # Preparar datos para actualizacion
        timestamp = str(int(time.time()))

        update_data = {
            "updatedAt": timestamp
        }

        # Campos permitidos para actualizar (name se usa como sort key y no se modifica aqui)
        allowed_fields = [
            "description", "imageUrl", "repoUrl", "demoUrl", "skills"
        ]

        for field in allowed_fields:
            if field in payload:
                update_data[field] = payload[field]

        # Si hay skills, actualizar tambien skillsIds
        if "skills" in payload:
            skills = payload["skills"]
            skills_ids = [s["skillId"] for s in skills if "skillId" in s]
            update_data["skillsIds"] = skills_ids

        # Llamar al repositorio
        updated_item = ProjectRepository.update_project(project_id, project_name, update_data)
        return updated_item
