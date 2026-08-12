from inventario.modelos import Producto


def test_producto_almacena_sus_atributos():
    producto = Producto(id=1, nombre="Arroz 1kg", categoria="Abarrotes", cantidad=120, precio=1.20)

    assert producto.id == 1
    assert producto.nombre == "Arroz 1kg"
    assert producto.categoria == "Abarrotes"
    assert producto.cantidad == 120
    assert producto.precio == 1.20
