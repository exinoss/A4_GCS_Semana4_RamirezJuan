from datetime import date

from .modelos import Producto
from .reportes import exportar_csv

PRODUCTOS_EJEMPLO = [
    Producto(id=1, nombre="Arroz 1kg", categoria="Abarrotes", cantidad=120, precio=1.20),
    Producto(
        id=2,
        nombre="Leche 1L",
        categoria="Lacteos",
        cantidad=80,
        precio=1.10,
        es_perecible=True,
        lote="L2026-08",
        fecha_caducidad=date(2026, 8, 25),
    ),
]


def main() -> None:
    ruta = exportar_csv(PRODUCTOS_EJEMPLO, "inventario.csv")
    print(f"Inventario exportado a {ruta}")
