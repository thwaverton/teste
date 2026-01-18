from typing import List, Optional
from app.models.processo import Processo

class ProcessoRepository:
    def __init__(self):
        self._storage = {}  # Dict for O(1) access by ID
        self._current_id = 1

    def save(self, processo: Processo) -> Processo:
        if processo.id is None:
            processo.id = self._current_id
            self._current_id += 1
        self._storage[processo.id] = processo
        return processo

    def find_all(self) -> List[Processo]:
        return list(self._storage.values())

    def find_by_id(self, id: int) -> Optional[Processo]:
        return self._storage.get(id)

    def find_by_numero_processo(self, numero_processo: str) -> Optional[Processo]:
        for processo in self._storage.values():
            if processo.numero_processo == numero_processo:
                return processo
        return None

    def delete(self, id: int) -> bool:
        if id in self._storage:
            del self._storage[id]
            return True
        return False
