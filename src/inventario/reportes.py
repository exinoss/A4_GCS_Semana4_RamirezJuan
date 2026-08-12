import csv
from pathlib import Path

from .modelos import Producto

CAMPOS = [
    "id",
    "nombre",
    "categoria",
    "cantidad",
    "precio",
    "es_perecible",
    "lote",
    "fecha_caducidad",
]


def exportar_csv(productos: list[Producto], ruta: str | Path) -> Path:
    ruta = Path(ruta)
    with ruta.open("w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=CAMPOS)
        escritor.writeheader()
        for producto in productos:
            fila = {campo: getattr(producto, campo) for campo in CAMPOS}
            fila["lote"] = producto.lote or ""
            fila["fecha_caducidad"] = (
                producto.fecha_caducidad.isoformat() if producto.fecha_caducidad else ""
            )
            escritor.writerow(fila)
    return ruta
