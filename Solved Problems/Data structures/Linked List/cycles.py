"""Floyd's two-pointer algorithm for singly linked lists."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass


@dataclass(eq=False)
class Node:
    value: object
    next: Node | None = None


class LinkedList:
    def __init__(self, init_list: Iterable | None = None):
        self.head: Node | None = None
        tail = None
        if init_list is not None:
            for value in init_list:
                node = Node(value)
                if tail is None:
                    self.head = node
                else:
                    tail.next = node
                tail = node

    def append(self, value: object) -> None:
        if self.head is None:
            self.head = Node(value)
            return
        if iscircular(self):
            raise ValueError("A cyclic list has no tail")
        node = self.head
        while node.next is not None:
            node = node.next
        node.next = Node(value)


@dataclass(frozen=True)
class Cycle:
    entry: Node
    length: int


def meeting_node(linked_list: LinkedList) -> Node | None:
    """Return the first meeting after a step, or None if the fast pointer exits."""
    slow = fast = linked_list.head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return slow
    return None


def iscircular(linked_list: LinkedList) -> bool:
    """Return True if following next links ever revisits a node."""
    return meeting_node(linked_list) is not None


def find_cycle(linked_list: LinkedList) -> Cycle | None:
    """Find the loop entry and length in O(n) time and O(1) auxiliary space."""
    runner = meeting_node(linked_list)
    if runner is None:
        return None

    entry = linked_list.head
    while entry is not runner:
        entry = entry.next
        runner = runner.next

    length = 1
    runner = entry.next
    while runner is not entry:
        runner = runner.next
        length += 1
    return Cycle(entry, length)
