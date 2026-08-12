from dataclasses import dataclass


@dataclass
class Producto:
    id: int
    nombre: str
    categoria: str
    cantidad: int
    precio: float
