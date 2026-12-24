"""Compare repeated tail searches with a single-pass linked-list builder."""

from cycles import LinkedList, Node


def create_linked_list(input_list):
    """Scanning from the head for each append takes quadratic time."""
    head = None
    for value in input_list:
        if head is None:
            head = Node(value)
        else:
            tail = head
            while tail.next is not None:
                tail = tail.next
            tail.next = Node(value)
    return head


def create_linked_list_better(input_list):
    """The shared constructor keeps a tail reference and runs in linear time."""
    return LinkedList(input_list).head


def print_linked_list(head):
    while head is not None:
        print(head.value)
        head = head.next


if __name__ == "__main__":
    for build in (create_linked_list, create_linked_list_better):
        for values in ([], [1], [1, 2, 3, 4, 5, 6]):
            node = build(values)
            for expected in values:
                assert node.value == expected
                node = node.next
            assert node is None
