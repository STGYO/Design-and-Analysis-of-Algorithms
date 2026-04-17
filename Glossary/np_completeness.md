# NP-Completeness Glossary

This page explains NP-completeness in simple language, then formal language.
If you are new, do not panic: read from top to bottom once slowly.

## 1) Decision Problem

### Simple Explanation

A decision problem has answer either "Yes" or "No".

### Example

"Does this graph have a cycle visiting each vertex exactly once?"

### Why Important

Complexity classes P, NP, NP-complete are defined for decision problems.

## 2) Polynomial Time

### Simple Explanation

If runtime grows like `n`, `n^2`, `n^3`, etc., we call it polynomial time.
These are considered tractable (efficient enough in theory).

### Common Mistake

Thinking polynomial always means fast in practice. Degree and constants still matter.

## 3) Exponential Time

### Simple Explanation

Runtime like `2^n`, `3^n`, or `n!` grows extremely quickly.
Even medium input sizes can become impossible.

## 4) Class P

### Formal Meaning

P is the set of decision problems solvable in polynomial time by deterministic algorithms.

### Intuition

Problems in P are "efficiently solvable" (at least theoretically).

## 5) Class NP

### Simple Explanation

NP problems are those where, if someone gives you a candidate solution, you can verify it quickly.

### Formal Meaning

NP is the set of decision problems with polynomial-time verification certificates.

### Important Clarification

NP does NOT mean "Not Polynomial".
It means "Nondeterministic Polynomial time" in theory terms.

## 6) Certificate (Witness)

### Simple Explanation

A certificate is evidence that helps verify a "Yes" answer quickly.

### Example

For Hamiltonian cycle, certificate can be the cycle order of vertices.
Verifier checks each edge and uniqueness quickly.

## 7) NP-Hard

### Formal Meaning

A problem is NP-hard if every problem in NP can be reduced to it in polynomial time.

### Key Point

NP-hard problems need not belong to NP.
They can be optimization problems or even undecidable in extreme cases.

## 8) NP-Complete

### Formal Meaning

A problem is NP-complete if:

1. it is in NP, and
2. it is NP-hard.

### Intuition

NP-complete problems are the hardest problems inside NP.

## 9) Polynomial-Time Reduction

### Simple Explanation

Reduction means converting one problem into another efficiently.
If A reduces to B, solving B efficiently helps solve A efficiently.

### Notation

`A <=p B` means A polynomial-time reduces to B.

### Why This Matters

Reductions are the core tool for hardness proofs.

## 10) The P vs NP Question

### Statement

Is every quickly verifiable problem also quickly solvable?
That is: does `P = NP`?

### Status

Still unsolved.
One of the most famous open problems in computer science.

## 11) Cook-Levin Theorem

### Meaning

Boolean SAT was the first problem proved NP-complete.
This theorem started modern NP-completeness theory.

## 12) Classic NP-Complete Problems

1. SAT
2. 3-SAT
3. Clique (decision form)
4. Vertex Cover (decision form)
5. Hamiltonian Cycle
6. Subset Sum
7. Knapsack (decision form)
8. Traveling Salesman Problem (decision form)

## 13) Decision vs Optimization

### Decision Example (TSP)

"Is there a tour of cost at most B?" -> Yes/No.

### Optimization Example (TSP)

"Find the minimum-cost tour."

### Relation

Optimization versions are usually NP-hard.
Decision versions are used for NP-complete classification.

## 14) Standard NP-Completeness Proof Template

1. Show target problem is in NP.
2. Pick a known NP-complete source problem.
3. Give polynomial-time reduction from source to target.
4. Prove correctness both ways:
   - source Yes -> target Yes
   - target Yes -> source Yes
5. Conclude target is NP-complete.

## 15) Mini Example of Proof Flow (Conceptual)

Suppose we prove 3-SAT <=p Problem X.

- Since 3-SAT is NP-complete, X is NP-hard.
- If we also show X in NP, then X is NP-complete.

## 16) Why NP-Completeness Is Useful

- Prevents wasting time seeking exact polynomial algorithm where unlikely.
- Encourages approximation, heuristics, parameterized approaches, or special cases.
- Helps compare hardness across different domains.

## 17) Common Beginner Mistakes

1. Forgetting to prove "in NP" step.
2. Reducing in wrong direction (must reduce known hard problem to target).
3. Using non-polynomial reduction, which breaks proof.
4. Proving only one direction of correctness.
5. Confusing NP-hard with NP-complete.

## 18) What To Do With NP-Hard Problems in Practice

1. Use approximation algorithms.
2. Use heuristics/metaheuristics.
3. Exploit structure (treewidth, bounded degree, etc.).
4. Use dynamic programming for small parameters.
5. Use SAT/ILP solvers for practical instances.

## Quick Memory Aid

- P: solve fast.
- NP: verify fast.
- NP-hard: at least as hard as NP.
- NP-complete: NP-hard + in NP.
- Reduction: hardness transfer tool.
