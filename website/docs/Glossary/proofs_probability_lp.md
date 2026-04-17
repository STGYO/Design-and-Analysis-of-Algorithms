# Proofs, Probability, and Linear Programming Glossary

This glossary helps beginners understand three support pillars used in algorithm design.

## Part A: Proof Methods

## 1) Why Proofs Matter

### Simple Explanation

A proof is a clear reason why an algorithm is correct.
Without proof, code may appear to work on a few tests but still fail generally.

## 2) Direct Proof

### Simple Explanation

Start from assumptions and move step by step to the conclusion.

### Mini Example

If `n` is even, `n=2k`. Then `n^2=4k^2=2(2k^2)` so `n^2` is even.

### Common Mistake

Skipping a key implication and assuming result is obvious.

## 3) Proof by Contradiction

### Simple Explanation

Assume opposite of what you want to prove, derive impossibility, then conclude original statement is true.

### Mini Example

Assume shortest path tree has a shorter alternative for one vertex; this contradicts relaxation optimality.

## 4) Proof by Contrapositive

### Simple Explanation

To prove `P -> Q`, prove `not Q -> not P`.

### Why Useful

Sometimes opposite direction is much easier to reason about.

## 5) Mathematical Induction

### Simple Explanation

Like climbing stairs:

- show first stair works (base case),
- show if one stair works, next one works (inductive step).

### Algorithm Use

Frequently used in recurrence proofs and loop correctness.

## 6) Loop Invariant

### Simple Explanation

A property that stays true before and after each loop iteration.

### Three Checks

1. Initialization: true before loop starts.
2. Maintenance: stays true after each iteration.
3. Termination: when loop stops, invariant gives final correctness.

### Mini Example

Insertion sort invariant: first `i-1` elements are sorted before each pass.

## Part B: Probability and Randomization

## 7) Probability Basics

### Event

Something that can happen (for example, choosing a pivot index).

### Probability Value

Number between 0 and 1 measuring likelihood.

### Expected Value

Long-run average result over many trials.

## 8) Randomized Algorithm

### Simple Explanation

Algorithm uses random choices during execution.

### Why Use Randomization

- Avoid adversarial inputs.
- Improve average behavior.
- Simplify algorithm design.

### Example

Randomized quicksort chooses random pivot to reduce chance of worst-case patterns.

## 9) Las Vegas vs Monte Carlo

### Las Vegas

Always correct; runtime is random.

### Monte Carlo

Runtime is usually bounded; answer may have small error probability.

### Common Mistake

Assuming all randomized algorithms can be wrong. Not true for Las Vegas class.

## 10) High-Probability Guarantees

### Simple Explanation

Event occurs with very high chance as input grows.

### Why Important

Useful in hashing, sampling, and approximation analysis.

## Part C: Linear Programming (LP)

## 11) Linear Programming Basics

### Simple Explanation

LP finds best value (maximize/minimize) under linear rules.

### Formal Structure

- Objective: optimize `c^T x`
- Constraints: linear inequalities/equalities like `Ax <= b`
- Variables: decision values.

## 12) Feasible Region

### Simple Explanation

All points that satisfy constraints.

### Geometry View

In two variables, feasible region is a polygonal area.

## 13) Optimal Solution

### Simple Explanation

Best feasible point for objective.

### Useful Fact

For standard LP, optimum occurs at a corner (extreme point) of feasible region.

## 14) LP Relaxation

### Simple Explanation

Remove integer restrictions to solve easier fractional problem.

### Why Used in Algorithms

Many NP-hard problems become manageable after LP relaxation; then rounding builds near-optimal integer answer.

## 15) Rounding Idea

### Simple Explanation

Convert fractional LP solution into valid discrete solution.

### Mini Example

If variable for selecting item is `0.9`, rounding may choose it as 1 under certain rules.

## 16) Why LP Appears in DAA

- Approximation algorithms
- Resource allocation
- Scheduling with constraints
- Network design and flow models

## 17) Common Beginner Mistakes

1. Mixing feasibility with optimality.
2. Forgetting to check all constraints after rounding.
3. Assuming LP relaxation always gives exact integer optimum.
4. Ignoring proof of approximation ratio.

## 18) How These Three Areas Connect

- Proofs show algorithm correctness.
- Probability explains randomized performance guarantees.
- LP provides optimization framework and approximation foundations.

Together, they make algorithm design both rigorous and practical.

## Quick Memory Aid

- Proof: "Why correct?"
- Probability: "How likely?"
- LP: "How to optimize under rules?"
