"""Reverse a singly linked list while preserving the input."""

from cycles import LinkedList as BaseList
from cycles import Node


class LinkedList(BaseList):
    def __iter__(self):
        node = self.head
        while node is not None:
            yield node.value
            node = node.next

    def __repr__(self):
        return str(list(self))


def reverse(linked_list):
    """Prepend each value to a new list in O(n) time."""
    result = LinkedList()
    for value in linked_list:
        result.head = Node(value, result.head)
    return result


if __name__ == "__main__":
    for values in ([], [1], [4, 2, 5, 1, -3, 0]):
        original = LinkedList(values)
        flipped = reverse(original)
        assert list(flipped) == values[::-1]
        assert list(original) == list(reverse(flipped)) == values
    print("Pass")
