# Data structures and algorithms

Four projects and a collection of Python exercises from my Udacity Data Structures and Algorithms Nanodegree. Start with [A* route planning](https://github.com/emmanuelaboah/Route_Planner-Project) for graph search or follow the two pointers below.

## Where does the loop begin?

In this list, the last node points back to C. A slow pointer takes one step at a time and a fast pointer takes two. They first meet at **D**. How can we recover the entry at **C** without storing the visited nodes?

![A points to B, then C, D and E. E points back to C. The three-node cycle begins at C and the two pointers meet at D.](docs/cycle.png)

Reset one pointer to A. Leave the other at D. Move both one step at a time. Their positions go from **A and D** to **B and E**, then **C and C**. One more lap from C gives the loop length of three.

[Read the implementation](Solved%20Problems/Data%20structures/Linked%20List/cycles.py) · [Follow the proof](Solved%20Problems/Data%20structures/Linked%20List/README.md) · [Inspect the tests](Solved%20Problems/Data%20structures/Linked%20List/test_cycles.py)

## Run the example

From the repository root with Python 3.12 or later, use the standard library to run the example and tests.

```sh
cd "Solved Problems/Data structures/Linked List"
python "Detecting Loops.py"
python -m unittest discover
```

The search takes linear time and constant extra space. The tests cover every possible cycle entry in lists of 1 through 64 nodes, including cycles of length one. All nodes in these cases share the same value, so the algorithm has to distinguish them by identity.

## Project index

| Project | Question |
| --- | --- |
| [Route planning](https://github.com/emmanuelaboah/Route_Planner-Project) | How many intersections does a straight-line estimate let A* skip? |
| [Data structures](https://github.com/emmanuelaboah/Show_Me_The_Data_Structures_Project) | How do you search nested groups when a child links back to an ancestor? |
| [Algorithms](https://github.com/emmanuelaboah/Problems_vs_Algorithms-Project) | Which half of a rotated sorted array can binary search discard? |
| [Call and text records](https://github.com/emmanuelaboah/Investigating-Texts-and-Calls-Project) | Which identifiers appear only as outgoing callers? |

Browse the [practice collection](Solved%20Problems/) for the original exercises on queues, trees, recursion and more.
