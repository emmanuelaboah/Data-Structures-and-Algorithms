"""Basic operations on a singly linked list, adapted from Udacity coursework."""

from collections.abc import Iterator

from cycles import LinkedList as BaseList
from cycles import Node


class LinkedList(BaseList):
    """An acyclic list. Search and removal act on the first matching value."""

    def __iter__(self) -> Iterator:
        node = self.head
        while node is not None:
            yield node.value
            node = node.next

    def to_list(self):
        return list(self)

    def prepend(self, value):
        self.head = Node(value, self.head)

    def pop(self):
        if self.head is None:
            return None
        first = self.head
        self.head = first.next
        return first.value

    def search(self, value):
        node = self.head
        if node is None:
            return None
        while node is not None:
            if node.value == value:
                return node
            node = node.next
        raise ValueError("Value not found in the list.")

    def remove(self, value):
        if self.head is None:
            return
        if self.head.value == value:
            self.pop()
            return
        node = self.head
        while node.next is not None:
            if node.next.value == value:
                node.next = node.next.next
                return
            node = node.next
        raise ValueError("Value not found in the list.")

    def insert(self, value, pos):
        """Insert at a zero-based position. Positions beyond the tail append."""
        if pos < 0:
            raise IndexError("Position must be nonnegative")
        if pos == 0 or self.head is None:
            self.prepend(value)
            return
        node = self.head
        for _ in range(pos - 1):
            if node.next is None:
                break
            node = node.next
        node.next = Node(value, node.next)

    def size(self):
        return sum(1 for _ in self)


if __name__ == "__main__":
    linked = LinkedList()
    assert linked.pop() is None
    linked.append(1)
    linked.prepend(2)
    linked.append(3)
    assert linked.to_list() == [2, 1, 3]
    assert linked.search(1) is linked.head.next
    linked.append(4)
    linked.append(3)
    linked.remove(1)
    linked.remove(3)
    assert linked.to_list() == [2, 4, 3]
    assert linked.pop() == 2
    linked.insert(5, 0)
    linked.insert(2, 1)
    linked.insert(9, 7)
    assert linked.to_list() == [5, 2, 4, 3, 9]
    assert linked.size() == 5
