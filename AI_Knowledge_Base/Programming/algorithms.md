# Algorithms

## Big O notation
Big O describes how running time or memory grows with input size n. Common classes from fast to slow: O(1), O(log n), O(n), O(n log n), O(n^2), O(2^n).

## Searching
- **Linear search:** check each item. O(n).
- **Binary search:** repeatedly halve a sorted list. O(log n).

## Sorting
- **Bubble, selection and insertion sort:** simple, O(n^2).
- **Merge sort:** divide, sort halves, merge. O(n log n) and stable, but uses extra memory.
- **Quicksort:** pick a pivot and partition. O(n log n) on average, O(n^2) in the worst case.
- Python's built-in `sorted` uses Timsort, which is O(n log n).

## Graph traversal
- **Breadth-first search (BFS):** explores level by level using a queue. Finds the shortest path in an unweighted graph.
- **Depth-first search (DFS):** goes as deep as possible first using a stack or recursion.
- **Dijkstra's algorithm:** finds shortest paths in a graph with non-negative weights, using a priority queue.

## Recursion
A function that calls itself with a smaller problem and a base case that stops it. Without a base case it causes a RecursionError.

## Dynamic programming
Break a problem into overlapping subproblems and store results so each is solved once. Fibonacci with memoisation drops from O(2^n) to O(n).

## Greedy algorithms
Make the best local choice at each step. They are fast but only give the best answer for some problems, such as coin change with standard coins.
