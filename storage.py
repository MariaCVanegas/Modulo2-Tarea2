import json
from datetime import datetime, timezone
from pathlib import Path

from data_structures.binary_search_tree import BinarySearchTree
from data_structures.linked_list import LinkedList

DATA_FILE = Path("data/store.json")


class Store:
    def __init__(self, data_file: Path = DATA_FILE) -> None:
        self._data_file = data_file
        self._products = BinarySearchTree()
        self._orders = LinkedList()
        self._next_order_id = 1

    def reset(self) -> None:
        self._products = BinarySearchTree()
        self._orders = LinkedList()
        self._next_order_id = 1

    def load(self) -> None:
        if not self._data_file.exists(): return
        with open(self._data_file, encoding="utf-8") as f:
            data = json.load(f)
        for product in data.get("productos", []):
            self._products.insert(product["id"], product)
        for order in data.get("pedidos", []):
            self._orders.append(order)
        orders = self._orders.all()
        if orders:
            self._next_order_id = max(o["id"] for o in orders) + 1

    def save(self) -> None:
        self._data_file.parent.mkdir(parents=True, exist_ok=True)
        with open(self._data_file, "w", encoding="utf-8") as f:
            json.dump({"productos": self._products.pre_order(), "pedidos": self._orders.all()}, f, indent=2, default=str)

    # Productos

    def name_exists(self, nombre: str) -> bool:
        return any(p["nombre"] == nombre for p in self._products.in_order())

    def add_product(self, product: dict) -> bool:
        inserted = self._products.insert(product["id"], product)
        if inserted: self.save()
        return inserted

    def get_product(self, product_id: int) -> dict | None:
        return self._products.search(product_id)

    def get_all_products(self) -> list[dict]:
        return self._products.in_order()

    def update_product(self, product_id: int, updated: dict) -> bool:
        updated_ok = self._products.update(product_id, updated)
        if updated_ok: self.save()
        return updated_ok

    def delete_product(self, product_id: int) -> dict | None:
        product = self._products.search(product_id)
        if product is None:
            return None
        self._products.delete(product_id)
        self.save()
        return product

    # Pedidos

    def add_order(self, order: dict) -> dict:
        now = datetime.now(timezone.utc).isoformat()
        order["id"] = self._next_order_id
        order["creado_en"] = now
        order["actualizado_en"] = now
        self._next_order_id += 1
        self._orders.append(order)
        self.save()
        return order

    def get_order(self, order_id: int) -> dict | None:
        return self._orders.find(order_id)

    def get_all_orders(self) -> list[dict]:
        return self._orders.all()

    def update_order(self, order_id: int, updated: dict) -> bool:
        updated["actualizado_en"] = datetime.now(timezone.utc).isoformat()
        updated_ok = self._orders.update(order_id, updated)
        if updated_ok: self.save()
        return updated_ok

    def delete_order(self, order_id: int) -> dict | None:
        order = self._orders.find(order_id)
        if order is None:
            return None
        self._orders.delete(order_id)
        self.save()
        return order


store = Store()
