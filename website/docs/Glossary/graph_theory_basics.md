# Graph Theory Basics Glossary

Graphs model relationships.
If objects are dots and connections are lines, that picture is a graph.

## 1) Vertex and Edge

### Simple Explanation

- Vertex (node): an object (city, person, webpage, etc.).
- Edge: a connection between two objects.

### Mini Example

Cities as vertices, roads as edges.

## 2) Directed vs Undirected Graph

### Undirected

Connection has no direction (A is connected to B, and B to A).

### Directed

Connection has direction (A -> B does not imply B -> A).

### Why This Matters

Some problems depend on one-way movement (web links, task dependency, traffic flow).

## 3) Weighted vs Unweighted Graph

### Unweighted

All edges treated equally.

### Weighted

Each edge has a value (distance, cost, time, risk).

### Mini Example

Road map with distance in kilometers is weighted.

## 4) Path, Length, and Cycle

### Path

Sequence of vertices connected by edges.

### Path Length

Number of edges (or sum of weights in weighted graphs).

### Cycle

Path that starts and ends at same vertex (with intermediate edges).

### Common Mistake

Confusing any repeated vertex path with a simple cycle definition.

## 5) Connectedness

### Connected Graph (Undirected)

Every pair of vertices has a path between them.

### Connected Component

A maximal connected part of a graph.

### Strongly Connected (Directed)

For every pair `(u, v)`, both `u -> v` and `v -> u` paths exist.

## 6) Degree Concepts

### Undirected Degree

Number of incident edges at a vertex.

### Directed In-degree

Number of incoming edges.

### Directed Out-degree

Number of outgoing edges.

### Why This Matters

Degree often affects complexity and network behavior analysis.

## 7) Trees and Forests

### Tree

Connected, acyclic undirected graph.

### Forest

A collection of trees (acyclic but not necessarily connected).

### Useful Fact

A tree with `V` vertices has exactly `V-1` edges.

## 8) DAG (Directed Acyclic Graph)

### Simple Explanation

A directed graph with no directed cycle.

### Why Important

DAGs model dependency order (build systems, course prerequisites, job scheduling).

### Algorithm Link

Topological sort exists only for DAGs.

## 9) Graph Representation

## 9.1 Adjacency Matrix

A `V x V` table where cell `(i,j)` indicates edge presence/weight.

### Pros

- O(1) edge lookup.
- Simple for dense graphs.

### Cons

- Uses O(V^2) memory.

## 9.2 Adjacency List

For each vertex, store list of neighbors.

### Pros

- Uses O(V+E) memory.
- Efficient for sparse graphs.

### Cons

- Edge lookup slower than matrix in worst case.

## 10) Traversal Basics

### BFS (Breadth-First Search)

Explores layer by layer from source.
Great for shortest path in unweighted graphs.

### DFS (Depth-First Search)

Goes deep before backtracking.
Useful for cycle detection, SCCs, topological logic.

## 11) Shortest Path Families

- Single-source shortest path: from one source to all others.
- All-pairs shortest path: every source to every destination.

### Algorithm Intuition

- Dijkstra: non-negative weights.
- Bellman-Ford: allows negative edges.
- Floyd-Warshall: all pairs via dynamic programming.

## 12) Minimum Spanning Tree (MST)

### Simple Explanation

Connect all vertices with minimum total edge weight and no cycles.

### Algorithms

- Kruskal: add smallest valid edges globally.
- Prim: grow one tree by cheapest crossing edge.

## 13) Flow Networks

### Terms

- Source: start node.
- Sink: destination node.
- Capacity: max possible flow on edge.
- Residual graph: remaining capacity view.

### Max Flow

Largest flow value from source to sink that satisfies capacity and conservation.

## 14) Why Graphs Matter in Real Life

- Social networks
- Transportation routing
- Internet packets
- Compiler dependency graphs
- Supply chains
- Recommendation systems

## 15) Common Beginner Mistakes

1. Mixing directed and undirected assumptions.
2. Using Dijkstra when negative edges exist.
3. Calling every connected digraph "strongly connected" without checking both directions.
4. Choosing adjacency matrix for very sparse graphs without memory check.

## Quick Memory Aid

- BFS -> queue -> layer-wise.
- DFS -> stack/recursion -> depth-wise.
- DAG -> no directed cycle -> topological order possible.
- MST -> connect all, no cycle, minimum total weight.
