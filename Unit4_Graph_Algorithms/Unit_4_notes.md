# Unit 4 Notes - Graph Algorithms

## Why This Unit Matters

Graphs model roads, social networks, dependencies, internet routing,
and many other real systems.
This unit teaches standard graph tools used in interviews and practice.

See [Graph Theory Basics](../Glossary/graph_theory_basics.md#1-vertex-and-edge).

## 1. Graph Representation

## 1.1 Adjacency Matrix

### Short Explanation

Store edges in a `V x V` table.

### Long Explanation

If `matrix[u][v]` is nonzero, edge exists from `u` to `v`.
This gives very fast edge existence checks.

### Complexity

1. Space: `O(V^2)`.
2. Edge check: `O(1)`.
3. Neighbor iteration: `O(V)`.

### When to Use

Dense graphs or many edge-check queries.

## 1.2 Adjacency List

### Short Explanation

Store neighbors for each vertex in a list.

### Long Explanation

Only existing edges are stored, so memory is saved in sparse graphs.

### Complexity

1. Space: `O(V+E)`.
2. Neighbor iteration: proportional to degree.

### When to Use

Sparse graphs and traversal-heavy workloads.

## 2. Graph Traversal

## 2.1 Breadth-First Search (BFS)

### Idea

Explore level by level using a queue.

### Pseudocode

```text
mark source visited
push source to queue
while queue not empty
  u = pop front
  for each neighbor v of u
    if not visited
      mark visited
      push v
```

### Complexity

1. Time: `O(V + E)` with adjacency list.
2. Space: `O(V)` for visited and queue.

### Typical Uses

1. Shortest path in unweighted graphs.
2. Level-order exploration.

## 2.2 Depth-First Search (DFS)

### Idea

Go deep first, then backtrack.

### Complexity

1. Time: `O(V + E)`.
2. Space: `O(V)` including recursion stack.

### Typical Uses

1. Cycle detection.
2. Connected components.
3. Topological sorting support.

## 3. Topological Sort

### Definition

A linear ordering of vertices in a DAG such that
for each edge `u -> v`, `u` appears before `v`.

### Methods

1. Kahn's algorithm (indegree + queue).
2. DFS finishing-time order.

### Complexity

`O(V + E)`.

## 4. Strongly Connected Components (SCC)

### Definition

In directed graph, SCC is a maximal set where each vertex
can reach every other vertex in the set.

### Algorithms

1. Kosaraju algorithm.
2. Tarjan algorithm.

### Why Useful

Compressing SCCs turns graph into DAG, simplifying analysis.

## 5. Minimum Spanning Tree Overview

MST is central in network design problems.

1. Kruskal: edge-sorting + DSU.
2. Prim: grow tree from start vertex.

(Detailed treatment started in Unit 3 and used again here.)

## 6. Single-Source Shortest Path (SSSP)

## 6.1 Bellman-Ford Algorithm

### Key Idea

Relax all edges repeatedly (`V-1` times).

### Strength

Handles negative edge weights and detects negative cycles.

### Complexity

`O(VE)`.

## 6.2 Dijkstra Algorithm

### Key Idea

Repeatedly finalize nearest unsettled vertex.

### Condition

Requires non-negative edge weights.

### Complexity

1. With heap: `O((V+E) log V)`.
2. With matrix: `O(V^2)`.

## 7. All-Pairs Shortest Path (APSP)

## 7.1 Floyd-Warshall Algorithm

### Idea

Dynamic programming over allowed intermediate vertices.

### Complexity

1. Time: `O(V^3)`.
2. Space: `O(V^2)`.

## 7.2 Johnson Algorithm

### Idea

Use Bellman-Ford for reweighting,
then run Dijkstra from each vertex.

### Complexity

Good for sparse graphs, about `O(VE log V)` with heap implementation.

## 8. Maximum Flow

## 8.1 Ford-Fulkerson Method

### Idea

Find augmenting paths in residual graph and push flow repeatedly.

### Terms

1. Capacity.
2. Residual capacity.
3. Augmenting path.

### Complexity Note

Depends on path selection.
Edmonds-Karp (BFS variant) gives polynomial bound `O(VE^2)`.

## 9. Worked Mini Example (BFS)

Graph edges: `(0,1), (0,2), (1,3), (2,4)`.
Start at `0`.

1. Level 0: `0`.
2. Level 1: `1,2`.
3. Level 2: `3,4`.

Traversal order (one possible): `0,1,2,3,4`.

## Unit 4 Summary

After this unit, you should be able to:

1. Choose matrix vs list representation.
2. Apply BFS/DFS for traversal and structure discovery.
3. Solve shortest-path tasks with correct algorithm selection.
4. Explain SCC, topological sort, and flow fundamentals.
