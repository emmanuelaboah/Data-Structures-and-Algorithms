"""Run the worked example from the course index."""

from cycles import LinkedList, Node, find_cycle, iscircular, meeting_node

__all__ = ["LinkedList", "Node", "find_cycle", "iscircular", "meeting_node"]

if __name__ == "__main__":
    example = LinkedList("ABCDE")
    entry = example.head.next.next
    entry.next.next.next = entry
    meeting = meeting_node(example)
    cycle = find_cycle(example)
    print(f"Meeting point {meeting.value}, entry {cycle.entry.value}, length {cycle.length}")
