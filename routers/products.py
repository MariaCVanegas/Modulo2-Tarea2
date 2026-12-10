from fastapi import APIRouter, HTTPException, Query

from models import Product, ProductCreate
from storage import store

router = APIRouter(prefix="/productos", tags=["Productos"])


@router.post("/", response_model=Product, status_code=201)
def create_product(product: ProductCreate):
    if store.name_exists(product.nombre):
        raise HTTPException(status_code=409, detail=f"Ya existe un producto con el nombre '{product.nombre}'")
    inserted = store.add_product(product.model_dump())
    if not inserted:
        raise HTTPException(status_code=409, detail=f"Ya existe un producto con id {product.id}")
    return store.get_product(product.id)


@router.get("/", response_model=list[Product])
def list_products(categoria: str | None = Query(default=None, description="(Opcional) Filtra por categoria", examples=["Perifericos"])):
    products = store.get_all_products()
    if categoria is not None:
        products = [p for p in products if p.get("categoria") == categoria]
    return products


@router.get("/{product_id}", response_model=Product)
def get_product(product_id: int):
    product = store.get_product(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail=f"Producto {product_id} no encontrado")
    return product


@router.put("/{product_id}", response_model=Product)
def update_product(product_id: int, data: ProductCreate):
    product = store.get_product(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail=f"Producto {product_id} no encontrado")
    if data.nombre != product["nombre"] and store.name_exists(data.nombre):
        raise HTTPException(status_code=409, detail=f"Ya existe un producto con el nombre '{data.nombre}'")
    updated = data.model_dump()
    updated["id"] = product_id
    store.update_product(product_id, updated)
    return store.get_product(product_id)


@router.delete("/{product_id}", response_model=Product)
def delete_product(product_id: int):
    deleted = store.delete_product(product_id)
    if deleted is None:
        raise HTTPException(status_code=404, detail=f"Producto {product_id} no encontrado")
    return deleted
