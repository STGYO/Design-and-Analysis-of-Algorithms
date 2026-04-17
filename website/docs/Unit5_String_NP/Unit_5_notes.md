# Unit 5 Notes - String Matching, Approximation, and NP-Completeness

## Why This Unit Matters

This unit connects practical pattern searching with advanced complexity theory.
It answers two major questions:

1. How do we find patterns quickly in text?
2. What do we do when exact optimization is too expensive?

## 1. String Matching Algorithms

Given text `T` (length `n`) and pattern `P` (length `m`),
find all positions where pattern appears.

## 1.1 Naive String Matching

### Short Explanation

Try matching pattern at every possible shift in text.

### Long Explanation

Very simple and easy to implement.
Good for small input or teaching, but may be slow for large data.

### Complexity

1. Worst-case time: `O(nm)`.
2. Space: `O(1)`.

## 1.2 Rabin-Karp Algorithm

### Idea

Use rolling hash to compare pattern and text windows quickly.

### Steps

1. Compute hash of pattern and first window.
2. Slide window using rolling update.
3. If hash matches, do character verification.

### Complexity

1. Expected: `O(n + m)`.
2. Worst (many collisions): `O(nm)`.

## 1.3 Finite Automata String Matching

### Idea

Precompute transition function for pattern,
then scan text in one pass.

### Complexity

1. Preprocessing: `O(m * Sigma)`.
2. Scanning: `O(n)`.

## 1.4 Knuth-Morris-Pratt (KMP)

### Idea

Use LPS (longest prefix suffix) table to avoid re-checking characters.

### Why It Is Better Than Naive

After mismatch, KMP reuses previous matching information.

### Complexity

1. Time: `O(n + m)`.
2. Space: `O(m)`.

## 2. Approximation Algorithms

Some optimization problems are very hard to solve exactly.
Approximation algorithms return near-optimal solutions with guarantees.

## 2.1 Vertex Cover Approximation

### Problem

Choose minimum vertices so every edge touches at least one chosen vertex.

### 2-Approx Strategy

Pick an uncovered edge `(u, v)`, include both `u` and `v`,
remove all covered edges, and repeat.

### Guarantee

Result size at most 2 times optimal.

## 2.2 Traveling Salesman Problem (TSP) Approximation

### Metric TSP

When triangle inequality holds, MST-based approximations are possible.

### Idea

Build MST, perform traversal, shortcut repeated vertices.

### Typical Guarantee

2-approx for metric version.

## 2.3 Set Cover Approximation

### Problem

Choose minimum sets that cover all required elements.

### Greedy Rule

At each step, choose set covering maximum uncovered elements.

### Guarantee

Approximation ratio related to `O(log n)`.

## 3. Randomization

### Short Explanation

Randomized algorithms use random choices during execution.

### Long Explanation

Randomization can:

1. improve expected running time,
2. reduce adversarial worst-case effects,
3. simplify implementation in some cases.

See [Randomized Algorithm](../Glossary/proofs_probability_lp.md#8-randomized-algorithm).

## 4. Linear Programming (LP)

### Short Explanation

LP optimizes a linear objective under linear constraints.

### Long Explanation

LP models many real planning tasks:

1. budget allocation,
2. transportation,
3. resource scheduling.

Many approximation algorithms use LP relaxation ideas.

See [Linear Programming Basics](../Glossary/proofs_probability_lp.md#11-linear-programming-basics).

## 5. NP-Completeness

## 5.1 Polynomial Time and Polynomial Verification

1. **P**: solvable in polynomial time.
2. **NP**: solutions verifiable in polynomial time.

See [Class P](../Glossary/np_completeness.md#4-class-p) and
[Class NP](../Glossary/np_completeness.md#5-class-np).

## 5.2 NP, NP-Hard, NP-Complete

1. NP-Complete problems are in NP and NP-hard.
2. If one NP-complete problem is solved in polynomial time,
   then all NP problems become polynomial-time solvable.

See [NP-Complete](../Glossary/np_completeness.md#8-np-complete).

## 5.3 Reducibility

To prove problem `B` is hard,
reduce known hard problem `A` to `B` in polynomial time.

See [Polynomial-Time Reduction](../Glossary/np_completeness.md#9-polynomial-time-reduction).

## 5.4 Proof Method Template

1. Show target problem is in NP.
2. Select known NP-complete source problem.
3. Give polynomial-time reduction.
4. Prove reduction correctness.
5. Conclude NP-completeness.

See [NP-Completeness Proof Template](../Glossary/np_completeness.md#14-standard-np-completeness-proof-template).

## 5.5 Examples of NP-Complete Problems

1. SAT.
2. 3-SAT.
3. Clique.
4. Vertex Cover.
5. Hamiltonian Cycle.
6. TSP decision version.

## 6. Worked Mini Example (KMP)

Pattern: `ABABC`.
Text: `ABABABC`.

1. Build LPS for pattern.
2. Compare text and pattern pointers.
3. On mismatch, jump using LPS instead of restarting from zero.

This avoids repeated comparisons and gives linear complexity.

## Unit 5 Summary

After this unit, you should be able to:

1. Select correct string matching algorithm by constraints.
2. Explain approximation guarantees for hard optimization problems.
3. Understand role of randomization and LP in algorithm design.
4. Describe NP-completeness and basic reduction proofs.
