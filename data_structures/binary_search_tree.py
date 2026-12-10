class BSTNode:
    def __init__(self, product_id: int, product: dict):
        self.product_id = product_id
        self.product = product
        self.left: "BSTNode | None" = None
        self.right: "BSTNode | None" = None


class BinarySearchTree:
    def __init__(self) -> None:
        self._root: BSTNode | None = None

    def insert(self, product_id: int, product: dict) -> bool:
        new_node = BSTNode(product_id, product)
        if self._root is None:
            self._root = new_node
            return True
        current = self._root
        while True:
            if product_id == current.product_id: return False
            if product_id < current.product_id:
                if current.left is None:
                    current.left = new_node
                    return True
                current = current.left
            else:
                if current.right is None:
                    current.right = new_node
                    return True
                current = current.right

    def search(self, product_id: int) -> dict | None:
        current = self._root
        while current is not None:
            if product_id == current.product_id: return current.product
            current = current.left if product_id < current.product_id else current.right
        return None

    def update(self, product_id: int, product: dict) -> bool:
        current = self._root
        while current is not None:
            if product_id == current.product_id:
                current.product = product
                return True
            current = current.left if product_id < current.product_id else current.right
        return False

    def delete(self, product_id: int) -> bool:
        parent: BSTNode | None = None
        current = self._root
        while current is not None and current.product_id != product_id:
            parent = current
            current = current.left if product_id < current.product_id else current.right
        if current is None: return False

        if current.left is not None and current.right is not None:
            successor_parent = current
            successor = current.right
            while successor.left is not None:
                successor_parent = successor
                successor = successor.left
            current.product_id = successor.product_id
            current.product = successor.product
            parent = successor_parent
            current = successor

        replacement = current.left if current.left is not None else current.right
        if parent is None: self._root = replacement
        elif parent.left is current: parent.left = replacement
        else: parent.right = replacement
        return True

    def in_order(self) -> list[dict]:
        result, stack, current = [], [], self._root
        while stack or current is not None:
            while current is not None:
                stack.append(current)
                current = current.left
            current = stack.pop()
            result.append(current.product)
            current = current.right
        return result

    def pre_order(self) -> list[dict]:
        if self._root is None: return []
        result, stack = [], [self._root]
        while stack:
            node = stack.pop()
            result.append(node.product)
            if node.right: stack.append(node.right)
            if node.left: stack.append(node.left)
        return result
