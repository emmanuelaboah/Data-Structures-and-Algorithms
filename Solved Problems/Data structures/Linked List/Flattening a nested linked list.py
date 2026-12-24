"""Merge sorted linked lists without changing the input nodes."""

from heapq import merge as merge_sorted


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

    def __repr__(self):
        return str(self.value)


class LinkedList:
    def __init__(self, head):
        self.head = head

    def __iter__(self):
        node = self.head
        while node is not None:
            yield node.value
            node = node.next

    def append(self, value):
        if self.head is None:
            self.head = Node(value)
            return
        tail = self.head
        while tail.next is not None:
            tail = tail.next
        tail.next = Node(value)

    def to_list(self):
        return list(self)


def _merge_sorted_lists(lists):
    """Merge k sorted lists in O(n log k) time for k >= 2, using O(k) extra space."""
    streams = (iter(linked) for linked in lists if linked is not None)
    sentinel = tail = Node(None)
    for value in merge_sorted(*streams):
        tail.next = Node(value)
        tail = tail.next
    return LinkedList(sentinel.next)


def merge(list1, list2):
    """Merge two lists in linear time, treating a missing list as empty."""
    return _merge_sorted_lists((list1, list2))


class NestedLinkedList(LinkedList):
    def flatten(self):
        return _merge_sorted_lists(self)


if __name__ == "__main__":
    left = LinkedList(Node(1))
    left.append(3)
    left.append(5)
    right = LinkedList(Node(2))
    right.append(4)
    assert merge(left, None).to_list() == left.to_list()
    assert merge(left, right).to_list() == [1, 2, 3, 4, 5]
    nested = NestedLinkedList(Node(left))
    nested.append(right)
    assert nested.flatten().to_list() == [1, 2, 3, 4, 5]
    nested.append(LinkedList(None))
    nested.append(LinkedList(Node(3)))
    result = nested.flatten()
    assert result.to_list() == [1, 2, 3, 3, 4, 5]
    assert result.head is not left.head
    assert left.to_list() == [1, 3, 5]
    assert right.to_list() == [2, 4]
    assert NestedLinkedList(None).flatten().head is None
