import csv

from inventario.modelos import Producto
from inventario.reportes import exportar_csv


def test_exportar_csv_incluye_las_columnas_base(tmp_path):
    productos = [Producto(id=1, nombre="Arroz 1kg", categoria="Abarrotes", cantidad=120, precio=1.20)]

    ruta = exportar_csv(productos, tmp_path / "inventario.csv")

    with ruta.open(encoding="utf-8") as archivo:
        filas = list(csv.DictReader(archivo))

    assert filas[0]["nombre"] == "Arroz 1kg"
    assert filas[0]["cantidad"] == "120"
