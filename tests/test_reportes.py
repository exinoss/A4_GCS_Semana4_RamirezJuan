import csv
from datetime import date

from inventario.modelos import Producto
from inventario.reportes import exportar_csv


def test_exportar_csv_incluye_las_columnas_base(tmp_path):
    productos = [Producto(id=1, nombre="Arroz 1kg", categoria="Abarrotes", cantidad=120, precio=1.20)]

    ruta = exportar_csv(productos, tmp_path / "inventario.csv")

    with ruta.open(encoding="utf-8") as archivo:
        filas = list(csv.DictReader(archivo))

    assert filas[0]["nombre"] == "Arroz 1kg"
    assert filas[0]["cantidad"] == "120"


def test_exportar_csv_incluye_lote_y_fecha_caducidad_de_perecibles(tmp_path):
    productos = [
        Producto(
            id=2,
            nombre="Leche 1L",
            categoria="Lacteos",
            cantidad=80,
            precio=1.10,
            es_perecible=True,
            lote="L2026-08",
            fecha_caducidad=date(2026, 8, 25),
        )
    ]

    ruta = exportar_csv(productos, tmp_path / "inventario.csv")

    with ruta.open(encoding="utf-8") as archivo:
        fila = next(csv.DictReader(archivo))

    assert fila["lote"] == "L2026-08"
    assert fila["fecha_caducidad"] == "2026-08-25"
