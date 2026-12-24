"""Swap two nodes by identity without changing their values."""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def swap_nodes(head, position_one, position_two):
    """Exchange zero-based positions in one pass with constant auxiliary space."""
    if not 0 <= position_one <= position_two:
        raise ValueError("Expected ordered nonnegative positions")

    # The sentinel makes swapping the head identical to swapping an interior node.
    sentinel = Node(None)
    sentinel.next = head
    before_left = before_right = sentinel
    for index in range(position_two):
        if before_right.next is None:
            raise IndexError("Position outside the list")
        before_right = before_right.next
        if index < position_one:
            before_left = before_right

    left, right = before_left.next, before_right.next
    if right is None:
        raise IndexError("Position outside the list")
    if left is right:
        return head
    if left.next is right:
        left.next = right.next
        right.next = left
    else:
        before_right.next = left
        left.next, right.next = right.next, left.next
    before_left.next = right
    return sentinel.next


def create_linked_list(arr):
    sentinel = tail = Node(None)
    for data in arr:
        tail.next = Node(data)
        tail = tail.next
    return sentinel.next


def print_linked_list(head):
    while head is not None:
        print(head.data, end=" ")
        head = head.next
    print()


def test_function(test_case):
    head, i, j = test_case
    expected = []
    node = head
    while node is not None:
        expected.append(node)
        node = node.next
    expected[i], expected[j] = expected[j], expected[i]
    result = node = swap_nodes(head, i, j)
    for item in expected:
        assert node is item
        node = node.next
    assert node is None
    return result


if __name__ == "__main__":
    for left in range(7):
        for right in range(left, 7):
            test_function((create_linked_list([3, 4, 5, 2, 6, 1, 9]), left, right))
