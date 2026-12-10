import pytest
from fastapi.testclient import TestClient

from main import app
from storage import store

client = TestClient(app)

PRODUCTO = {
    "id": 1,
    "nombre": "Teclado mecanico Logitech G PRO K/DA",
    "descripcion": "Teclado mecanico para gaming RGB, alambrico, switchs azules, con cable USB-C",
    "categoria": "Perifericos",
    "precio": 160,
}

PEDIDO = {
    "nombre_cliente": "Maria Vanegas",
    "articulos": [{"id_producto": 1, "cantidad": 2}],
}


@pytest.fixture(autouse=True)
def limpiar_store(tmp_path):
    store._data_file = tmp_path / "test.json"
    store.reset()
    yield


# ---------------------------------------------------------------------------
# Productos
# ---------------------------------------------------------------------------


def test_crear_producto():
    r = client.post("/productos/", json=PRODUCTO)
    assert r.status_code == 201
    assert r.json()["nombre"] == PRODUCTO["nombre"]


def test_crear_producto_id_duplicado():
    client.post("/productos/", json=PRODUCTO)
    r = client.post("/productos/", json=PRODUCTO)
    assert r.status_code == 409


def test_crear_producto_nombre_duplicado():
    client.post("/productos/", json=PRODUCTO)
    duplicado = {**PRODUCTO, "id": 99}
    r = client.post("/productos/", json=duplicado)
    assert r.status_code == 409


def test_obtener_producto():
    client.post("/productos/", json=PRODUCTO)
    r = client.get("/productos/1")
    assert r.status_code == 200
    assert r.json()["id"] == 1


def test_obtener_producto_no_existe():
    r = client.get("/productos/999")
    assert r.status_code == 404


def test_listar_productos():
    client.post("/productos/", json=PRODUCTO)
    r = client.get("/productos/")
    assert r.status_code == 200
    assert len(r.json()) == 1


def test_listar_productos_filtro_categoria():
    client.post("/productos/", json=PRODUCTO)
    r = client.get("/productos/?categoria=Perifericos")
    assert len(r.json()) == 1
    r = client.get("/productos/?categoria=Otra")
    assert len(r.json()) == 0


def test_actualizar_producto():
    client.post("/productos/", json=PRODUCTO)
    actualizado = {**PRODUCTO, "precio": 59.99}
    r = client.put("/productos/1", json=actualizado)
    assert r.status_code == 200
    assert r.json()["precio"] == 59.99


def test_eliminar_producto():
    client.post("/productos/", json=PRODUCTO)
    r = client.delete("/productos/1")
    assert r.status_code == 200
    assert r.json()["id"] == 1
    r = client.get("/productos/1")
    assert r.status_code == 404


# ---------------------------------------------------------------------------
# Pedidos
# ---------------------------------------------------------------------------


def test_crear_pedido():
    client.post("/productos/", json=PRODUCTO)
    r = client.post("/pedidos/", json=PEDIDO)
    assert r.status_code == 201
    assert r.json()["nombre_cliente"] == PEDIDO["nombre_cliente"]
    assert r.json()["total"] == round(160 * 2, 2)


def test_crear_pedido_producto_no_existe():
    r = client.post("/pedidos/", json=PEDIDO)
    assert r.status_code == 404


def test_obtener_pedido():
    client.post("/productos/", json=PRODUCTO)
    client.post("/pedidos/", json=PEDIDO)
    r = client.get("/pedidos/1")
    assert r.status_code == 200
    assert r.json()["id"] == 1


def test_obtener_pedido_no_existe():
    r = client.get("/pedidos/999")
    assert r.status_code == 404


def test_listar_pedidos():
    client.post("/productos/", json=PRODUCTO)
    client.post("/pedidos/", json=PEDIDO)
    r = client.get("/pedidos/")
    assert r.status_code == 200
    assert len(r.json()) == 1


def test_listar_pedidos_filtro_cliente():
    client.post("/productos/", json=PRODUCTO)
    client.post("/pedidos/", json=PEDIDO)
    r = client.get("/pedidos/?cliente=Maria Vanegas")
    assert len(r.json()) == 1
    r = client.get("/pedidos/?cliente=Otro")
    assert len(r.json()) == 0


def test_actualizar_pedido():
    client.post("/productos/", json=PRODUCTO)
    client.post("/pedidos/", json=PEDIDO)
    r = client.patch("/pedidos/1", params={"estado": "pagado"})
    assert r.status_code == 200
    assert r.json()["estado"] == "pagado"


def test_eliminar_pedido():
    client.post("/productos/", json=PRODUCTO)
    client.post("/pedidos/", json=PEDIDO)
    r = client.delete("/pedidos/1")
    assert r.status_code == 200
    assert r.json()["id"] == 1
    r = client.get("/pedidos/1")
    assert r.status_code == 404
