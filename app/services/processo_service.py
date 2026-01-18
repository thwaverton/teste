from typing import List, Optional
from app.models.processo import Processo
from app.repositories.processo_repository import ProcessoRepository

class ProcessoService:
    def __init__(self, repository: ProcessoRepository):
        self.repository = repository

    def create_processo(self, data: dict) -> Processo:
        # Validação simples
        if not data.get("numero_processo") or not data.get("parte_autora") or not data.get("parte_re"):
            raise ValueError("Campos obrigatórios: numero_processo, parte_autora, parte_re")

        # Validação de unicidade
        if self.repository.find_by_numero_processo(data["numero_processo"]):
            raise ValueError(f"Processo com número {data['numero_processo']} já existe.")

        processo = Processo(
            numero_processo=data["numero_processo"],
            parte_autora=data["parte_autora"],
            parte_re=data["parte_re"],
            status=data.get("status", "em andamento")
        )
        return self.repository.save(processo)

    def list_processos(self) -> List[Processo]:
        return self.repository.find_all()

    def get_processo(self, id: int) -> Optional[Processo]:
        return self.repository.find_by_id(id)

    def update_status(self, id: int, new_status: str) -> Optional[Processo]:
        processo = self.repository.find_by_id(id)
        if not processo:
            return None
        
        processo.status = new_status
        # Como é em memória, a referência já atualiza. 
        # Num banco real, chamaria repository.save(processo) ou update.
        self.repository.save(processo) 
        return processo

    def delete_processo(self, id: int) -> bool:
        return self.repository.delete(id)
