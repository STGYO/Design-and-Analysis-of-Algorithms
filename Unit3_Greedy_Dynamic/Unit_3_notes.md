# Unit 3 Notes - Greedy and Dynamic Programming

## Why This Unit Matters

Many real problems look impossible at first.
Greedy and Dynamic Programming (DP) are two major strategies
that convert hard problems into structured solutions.

## 1. Greedy Algorithms

## 1.1 Core Idea

### Short Explanation

A greedy algorithm picks the best immediate step at each point.

### Long Explanation

Imagine climbing stairs and always stepping to the nearest safe tile.
That local choice can be smart, but only some problems allow this.

A greedy method is correct when:

1. **Greedy-choice property** holds.
2. **Optimal substructure** exists.

Proof techniques often use exchange arguments.

## 1.2 Activity Selection Problem

### Problem

Choose maximum number of non-overlapping activities.

### Greedy Rule

Pick activity that finishes earliest, then continue.

### Pseudocode

```text
sort activities by finish time
pick first activity
for each next activity
  if start >= finish_of_last_picked
    pick it
```

### Complexity

1. Sorting dominates: `O(n log n)`.
2. Selection scan: `O(n)`.

## 1.3 Minimum Spanning Tree (MST)

MST connects all vertices with minimum total edge weight.
See [Graph Theory Basics](../Glossary/graph_theory_basics.md#1-vertex-and-edge).

### Kruskal Algorithm

1. Sort edges by weight.
2. Add smallest edge that does not create cycle.
3. Use Disjoint Set Union (DSU) for cycle checks.

#### Complexity

`O(E log E)` due to edge sorting.

### Prim Algorithm

1. Start from one vertex.
2. Repeatedly add minimum edge connecting tree to new vertex.

#### Complexity

1. With binary heap: `O(E log V)`.
2. With matrix implementation: `O(V^2)`.

## 1.4 Shortest Path Concept

Greedy shortest-path algorithms use **relaxation**.
Relaxation means improving a known distance by a better route.

## 1.5 Fractional Knapsack (Greedy)

### Idea

Take items by highest value/weight ratio first.
Fractions of item are allowed.

### Complexity

1. Sort by ratio: `O(n log n)`.
2. Fill pass: `O(n)`.

## 2. Dynamic Programming (DP)

## 2.1 Core Idea

### Short Explanation

DP solves overlapping subproblems once and reuses answers.

### Long Explanation

If plain recursion repeats the same work many times,
DP stores solved subproblems in a table.

### Principle of Optimality

An optimal solution is built from optimal subsolutions.

### Memoization vs Tabulation

1. Memoization: top-down recursion with cache.
2. Tabulation: bottom-up table filling.

## 2.2 Making Change Problem

### Problem

Find minimum number of coins for a target amount.

### Recurrence

`dp[x] = 1 + min(dp[x - coin])` over valid coins.

### Complexity

`O(n * amount)` for `n` coin types.

## 2.3 Assembly Line Scheduling

### Idea

At each station, choose staying on same line or switching lines,
taking transfer cost into account.

### Complexity

`O(n)` for `n` stations.

## 2.4 0/1 Knapsack (DP)

### Problem

Each item either taken once or not taken.

### State

`dp[i][w]` = best value using first `i` items and capacity `w`.

### Transition

1. Skip item `i`.
2. Take item `i` if `weight <= w`.

### Complexity

`O(nW)` time and `O(nW)` space.

## 2.5 Matrix Chain Multiplication

### Problem

Choose matrix multiplication order minimizing scalar multiplications.

### State

`dp[i][j]` = minimum cost to multiply matrices from `i` to `j`.

### Complexity

`O(n^3)` time and `O(n^2)` space.

## 2.6 Longest Common Subsequence (LCS)

### Problem

Find longest sequence appearing in same relative order in two strings.

### State

Use prefix DP table; when characters match, extend diagonal.

### Complexity

`O(nm)` time and `O(nm)` space.

## 3. Greedy vs Dynamic Programming

1. Greedy makes immediate decisions and does not revisit.
2. DP explores all needed states systematically.
3. Greedy is often faster, but only works when proof conditions hold.
4. DP is more general for optimization with overlap.

## 4. Worked Mini Comparison

### Fractional Knapsack

Greedy is optimal because taking highest ratio first is always safe.

### 0/1 Knapsack

Greedy ratio can fail.
DP is used to guarantee optimal answer.

## 5. Complexity and Tradeoff Notes

DP often uses extra memory to save repeated time.
See [Time-Space Tradeoff](../Glossary/complexity_analysis.md#7-time-space-tradeoff).

## Unit 3 Summary

After this unit, you should be able to:

1. Identify when greedy can be proven correct.
2. Model DP states and transitions clearly.
3. Solve classic optimization problems using DP tables.
4. Compare greedy and DP strategies based on problem structure.
