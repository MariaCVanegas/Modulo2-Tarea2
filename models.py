from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field, computed_field


class ProductCreate(BaseModel):
    id: int = Field(gt=0, description="ID unico del producto", examples=[1])
    nombre: str = Field(min_length=1, max_length=100, examples=["Teclado mecanico Logitech G PRO K/DA"])
    descripcion: str = Field(default="", max_length=500, examples=["Teclado mecanico para gaming RGB, alambrico, switchs azules, con cable USB-C"])
    categoria: str | None = Field(default=None, max_length=50, examples=["Perifericos"])
    precio: float = Field(gt=0, description="El precio debe ser mayor a 0", examples=[160])


class Product(ProductCreate):
    @computed_field
    @property
    def precio_formateado(self) -> str:
        return f"${self.precio:.2f}"


class OrderStatus(str, Enum):
    PENDIENTE = "pendiente"
    PAGADO = "pagado"
    ENVIADO = "enviado"
    ENTREGADO = "entregado"
    CANCELADO = "cancelado"


class ItemIn(BaseModel):
    id_producto: int = Field(gt=0, examples=[10])
    cantidad: int = Field(gt=0, le=100, examples=[2])


class OrderCreate(BaseModel):
    nombre_cliente: str = Field(min_length=1, max_length=100, examples=["Maria Vanegas"])
    articulos: list[ItemIn] = Field(min_length=1)


class Item(BaseModel):
    id_producto: int
    nombre_producto: str
    precio_unitario: float
    cantidad: int
    subtotal: float


class Order(BaseModel):
    id: int
    nombre_cliente: str
    estado: OrderStatus = OrderStatus.PENDIENTE
    articulos: list[Item]
    total: float
    creado_en: datetime
    actualizado_en: datetime


class OrderUpdate(BaseModel):
    nombre_cliente: str | None = Field(default=None, max_length=100, examples=["Maria Vanegas"])
    estado: OrderStatus | None = Field(default=None, examples=[OrderStatus.PAGADO])
