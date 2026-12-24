import unittest

from cycles import LinkedList, find_cycle, iscircular


class CycleTests(unittest.TestCase):
    def test_every_entry_through_64_nodes(self):
        for size in range(1, 65):
            linked = LinkedList([0] * size)
            nodes = []
            node = linked.head
            while node is not None:
                nodes.append(node)
                node = node.next
            self.assertEqual(len(nodes), size)
            self.assertFalse(iscircular(linked))
            self.assertIsNone(find_cycle(linked))

            for index, entry in enumerate(nodes):
                with self.subTest(size=size, entry=index):
                    nodes[-1].next = entry
                    self.assertTrue(iscircular(linked))
                    cycle = find_cycle(linked)
                    self.assertIs(cycle.entry, entry)
                    self.assertEqual(cycle.length, size - index)
                    self.assertEqual([n.next for n in nodes], nodes[1:] + [entry])

    def test_append_to_empty_and_acyclic_lists(self):
        linked = LinkedList()
        self.assertIsNone(find_cycle(linked))
        self.assertFalse(iscircular(linked))
        linked.append(4)
        linked.append(4)
        self.assertIsNone(find_cycle(linked))
        self.assertEqual(linked.head.next.value, 4)

    def test_cyclic_append_leaves_links_intact(self):
        linked = LinkedList([1])
        linked.head.next = linked.head
        with self.assertRaises(ValueError):
            linked.append(2)
        self.assertIs(linked.head.next, linked.head)
