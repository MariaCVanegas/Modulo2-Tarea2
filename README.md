# Store API

API RESTful para gestion de productos y pedidos construida con FastAPI. Los productos se almacenan en un arbol binario de busqueda (BST) y los pedidos en una lista enlazada. Los datos persisten en un archivo JSON.

## Instalacion

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Ejecutar

```bash
uvicorn main:app --reload
```

Swagger interactivo en: **http://127.0.0.1:8000/docs**

## Tests

```bash
pytest tests/ -v
```

---

## Como usar la API

El flujo basico es: primero crea productos, luego crea pedidos usando los IDs de esos productos.

### 1. Crear un producto

```
POST /productos/
```

```json
{
  "id": 1,
  "nombre": "Teclado mecanico Logitech G PRO K/DA",
  "descripcion": "Teclado mecanico para gaming RGB, alambrico, switchs azules, con cable USB-C",
  "categoria": "Perifericos",
  "precio": 160
}
```

> - El `id` lo eliges tu y no puede repetirse.
> - El `nombre` tampoco puede repetirse.
> - `descripcion` y `categoria` son opcionales.

### 2. Listar productos

```
GET /productos/
GET /productos/?categoria=Perifericos
```

Devuelve todos los productos ordenados por ID. El filtro por `categoria` es opcional.

### 3. Obtener, actualizar o eliminar un producto por ID

```
GET    /productos/1
PUT    /productos/1
DELETE /productos/1
```

Para el `PUT` envia el mismo body que al crear, con los campos que quieres cambiar.

---

### 4. Crear un pedido

```
POST /pedidos/
```

```json
{
  "nombre_cliente": "Maria Vanegas",
  "articulos": [
    { "id_producto": 1, "cantidad": 2 }
  ]
}
```

> - Los productos deben existir antes de crear el pedido.
> - El precio y nombre del producto se copian en el momento de la compra.
> - El total y subtotales se calculan automaticamente.

### 5. Listar pedidos

```
GET /pedidos/
GET /pedidos/?cliente=Maria Vanegas
```

El filtro por `cliente` es opcional y es exacto (distingue mayusculas).

### 6. Actualizar un pedido

```
PATCH /pedidos/1?estado=pagado
PATCH /pedidos/1?nombre_cliente=Maria Vanegas
```

Los campos se envian como parametros de consulta (query), no en el body. Ambos son opcionales.

Estados disponibles: `pendiente`, `pagado`, `enviado`, `entregado`, `cancelado`. En Swagger aparecen como lista desplegable.

### 7. Eliminar un pedido

```
DELETE /pedidos/1
```

---

## Estructura del proyecto

```
├── data_structures/
│   ├── binary_search_tree.py   # BST para productos
│   └── linked_list.py          # Lista enlazada para pedidos
├── routers/
│   ├── products.py             # Endpoints de productos
│   └── orders.py               # Endpoints de pedidos
├── tests/
│   └── test_api.py             # Tests automaticos
├── models.py                   # Modelos Pydantic
├── storage.py                  # Persistencia en JSON
├── main.py                     # Punto de entrada
└── requirements.txt
```
