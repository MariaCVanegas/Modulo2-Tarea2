class ListNode:
    def __init__(self, order: dict):
        self.order = order
        self.next: "ListNode | None" = None


class LinkedList:
    def __init__(self) -> None:
        self._head: ListNode | None = None
        self._tail: ListNode | None = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def append(self, order: dict) -> None:
        new_node = ListNode(order)
        if self._tail is None: self._head = new_node
        else: self._tail.next = new_node
        self._tail = new_node
        self._size += 1

    def find(self, order_id: int) -> dict | None:
        current = self._head
        while current is not None:
            if current.order["id"] == order_id: return current.order
            current = current.next
        return None

    def update(self, order_id: int, updated_order: dict) -> bool:
        current = self._head
        while current is not None:
            if current.order["id"] == order_id:
                current.order = updated_order
                return True
            current = current.next
        return False

    def delete(self, order_id: int) -> bool:
        previous: ListNode | None = None
        current = self._head
        while current is not None and current.order["id"] != order_id:
            previous = current
            current = current.next
        if current is None: return False
        if previous is None: self._head = current.next
        else: previous.next = current.next
        if current is self._tail: self._tail = previous
        self._size -= 1
        return True

    def all(self) -> list[dict]:
        result, current = [], self._head
        while current is not None:
            result.append(current.order)
            current = current.next
        return result
