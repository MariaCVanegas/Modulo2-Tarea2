from fastapi import APIRouter, HTTPException, Query

from models import Order, OrderCreate, OrderStatus
from storage import store

router = APIRouter(prefix="/pedidos", tags=["Pedidos"])


@router.post("/", response_model=Order, status_code=201)
def create_order(data: OrderCreate):
    items = []
    total = 0.0

    for item in data.articulos:
        product = store.get_product(item.id_producto)
        if product is None:
            raise HTTPException(
                status_code=404,
                detail=f"Producto {item.id_producto} no encontrado"
            )
        subtotal = round(product["precio"] * item.cantidad, 2)
        items.append({
            "id_producto": item.id_producto,
            "nombre_producto": product["nombre"],
            "precio_unitario": product["precio"],
            "cantidad": item.cantidad,
            "subtotal": subtotal,
        })
        total += subtotal

    order = store.add_order({
        "nombre_cliente": data.nombre_cliente,
        "estado": "pendiente",
        "articulos": items,
        "total": round(total, 2),
    })
    return order


@router.get("/", response_model=list[Order])
def list_orders(cliente: str | None = Query(default=None, description="(Opcional) Filtra pedidos por nombre del cliente", examples=["Maria Vanegas"])):
    orders = store.get_all_orders()
    if cliente is not None:
        orders = [p for p in orders if p.get("nombre_cliente") == cliente]
    return orders


@router.get("/{order_id}", response_model=Order)
def get_order(order_id: int):
    order = store.get_order(order_id)
    if order is None:
        raise HTTPException(status_code=404, detail=f"Pedido {order_id} no encontrado")
    return order


@router.patch("/{order_id}", response_model=Order)
def update_order(
    order_id: int,
    estado: OrderStatus | None = Query(default=None, description="Nuevo estado del pedido"),
    nombre_cliente: str | None = Query(default=None, max_length=100, description="Nuevo nombre del cliente"),
):
    order = store.get_order(order_id)
    if order is None:
        raise HTTPException(status_code=404, detail=f"Pedido {order_id} no encontrado")

    if nombre_cliente is not None:
        order["nombre_cliente"] = nombre_cliente
    if estado is not None:
        order["estado"] = estado.value

    store.update_order(order_id, order)
    return store.get_order(order_id)


@router.delete("/{order_id}", response_model=Order)
def delete_order(order_id: int):
    deleted = store.delete_order(order_id)
    if deleted is None:
        raise HTTPException(status_code=404, detail=f"Pedido {order_id} no encontrado")
    return deleted
