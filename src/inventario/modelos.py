from dataclasses import dataclass
from datetime import date


@dataclass
class Producto:
    id: int
    nombre: str
    categoria: str
    cantidad: int
    precio: float
    es_perecible: bool = False
    lote: str | None = None
    fecha_caducidad: date | None = None

    def __post_init__(self) -> None:
        if self.es_perecible and (self.lote is None or self.fecha_caducidad is None):
            raise ValueError(
                "Los productos perecibles requieren 'lote' y 'fecha_caducidad'"
            )
