# Data Structures

## Array / list
Items stored in order. Access by index is O(1). Inserting or deleting in the middle is O(n) because items must shift. Python lists are dynamic arrays.

## Linked list
Each node holds a value and a pointer to the next node. Inserting or deleting at a known node is O(1), but finding an item is O(n) and there is no index access.

## Stack
Last in, first out (LIFO). Operations are push and pop, both O(1). Used for undo, function call tracking and parsing brackets. In Python, use a list with `append` and `pop`.

## Queue
First in, first out (FIFO). Operations are enqueue and dequeue. Used for task scheduling and breadth-first search. In Python, use `collections.deque`.

## Hash table
Maps keys to values using a hash function. Average lookup, insert and delete are O(1). Collisions are handled by chaining or probing. Python's `dict` and `set` are hash tables.

## Tree
A hierarchy of nodes. A **binary search tree** keeps smaller values on the left and larger on the right, giving O(log n) search when balanced. B-trees are used in databases because they store many keys per node and need few disk reads.

## Heap
A tree that keeps the smallest (min-heap) or largest (max-heap) item at the top. Getting the top is O(1) and inserting is O(log n). It is used for priority queues. Python provides `heapq`.

## Graph
Nodes connected by edges, stored as an adjacency list or an adjacency matrix. Used for maps, networks and dependencies.

## Hash table versus B-tree
A hash table is faster for exact-match lookups but has no ordering. A B-tree keeps keys sorted, so it supports range queries and ordered scans in O(log n).
