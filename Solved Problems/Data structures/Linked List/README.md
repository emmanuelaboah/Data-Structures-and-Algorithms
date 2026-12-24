# Finding a cycle with two pointers

[The example](Detecting%20Loops.py) links E back to C. [The implementation](cycles.py) uses Floyd’s algorithm to answer three questions. Is there a cycle? Which node starts it? How many nodes belong to it?

![The three-node loop C to D to E to C follows the prefix A to B.](../../../docs/cycle.png)

| Step | Slow pointer | Fast pointer |
| ---: | --- | --- |
| 0 | A | A |
| 1 | B | C |
| 2 | C | E |
| 3 | D | D |

## Why the reset works

After *t* steps, the slow pointer has traveled *t* links and the fast pointer has traveled *2t*. If the fast pointer reaches the end, the list has no cycle. Inside a cycle, the faster pointer gains one position per step, so the two must meet.

At the meeting, the extra *t* links traveled by the fast pointer are a whole number of laps. Call the distance from the head to the cycle entry *p*. Reset one pointer to the head and advance both by *p* steps. One has traveled *p* links from the head and the other *t + p*. The extra laps land them at the same entry. They cannot have met earlier because the reset pointer was still outside the cycle.

Finally, walk once around the cycle to count its nodes. The three passes together take **O(n) time and O(1) extra space** for *n* reachable nodes.

## Try it

Run `python "Detecting Loops.py"` and `python -m unittest discover` in this directory. The [tests](test_cycles.py) also check that the search leaves every link unchanged.

[All projects](../../../README.md)

## Related examples

- [List construction](Implementing%20and%20traversing%20a%20linked%20list%20%281%29.py) compares a tail pointer with repeated scans from the head.
- [List operations](Linked%20List%20Practice.py) implements insertion, search and removal.
- [Reversal](Reverse%20a%20Linked%20List.py) copies values into a new list and leaves the original intact.
- [Node swaps](Swap-Nodes.py) checks every ordered pair of positions in a seven-node list.
- [Flattening](Flattening%20a%20nested%20linked%20list.py) merges sorted lists while preserving duplicate values.
