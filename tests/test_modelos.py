from datetime import date

import pytest

from inventario.modelos import Producto


def test_producto_almacena_sus_atributos():
    producto = Producto(id=1, nombre="Arroz 1kg", categoria="Abarrotes", cantidad=120, precio=1.20)

    assert producto.id == 1
    assert producto.nombre == "Arroz 1kg"
    assert producto.categoria == "Abarrotes"
    assert producto.cantidad == 120
    assert producto.precio == 1.20


def test_producto_perecible_requiere_lote_y_fecha_caducidad():
    with pytest.raises(ValueError):
        Producto(id=2, nombre="Leche 1L", categoria="Lacteos", cantidad=80, precio=1.10, es_perecible=True)


def test_producto_perecible_valido_con_lote_y_fecha_caducidad():
    producto = Producto(
        id=2,
        nombre="Leche 1L",
        categoria="Lacteos",
        cantidad=80,
        precio=1.10,
        es_perecible=True,
        lote="L2026-08",
        fecha_caducidad=date(2026, 8, 25),
    )

    assert producto.lote == "L2026-08"
    assert producto.fecha_caducidad == date(2026, 8, 25)
