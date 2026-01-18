from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

@dataclass
class Processo:
    numero_processo: str
    parte_autora: str
    parte_re: str
    status: str = "em andamento"
    id: Optional[int] = None
    data_criacao: datetime = field(default_factory=datetime.now)

    def to_dict(self):
        return {
            "id": self.id,
            "numero_processo": self.numero_processo,
            "parte_autora": self.parte_autora,
            "parte_re": self.parte_re,
            "status": self.status,
            "data_criacao": self.data_criacao.isoformat()
        }
