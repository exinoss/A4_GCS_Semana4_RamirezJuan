import csv
from pathlib import Path

from .modelos import Producto

CAMPOS = ["id", "nombre", "categoria", "cantidad", "precio"]


def exportar_csv(productos: list[Producto], ruta: str | Path) -> Path:
    ruta = Path(ruta)
    with ruta.open("w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=CAMPOS)
        escritor.writeheader()
        for producto in productos:
            escritor.writerow({campo: getattr(producto, campo) for campo in CAMPOS})
    return ruta
