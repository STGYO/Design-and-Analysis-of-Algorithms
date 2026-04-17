# Unit 1 Notes - Introduction to Algorithms

## Why This Unit Matters

Before we learn many algorithms, we must learn how to **think about algorithms**.
This unit teaches you how to answer questions like:

1. Is this algorithm clear and correct?
2. Will it still work well when input becomes huge?
3. How do we compare two algorithms fairly?

If you understand Unit 1 deeply, every later unit becomes easier.

## 1. Characteristics of an Algorithm

### Short Explanation

An algorithm is a step-by-step method to solve a problem.

### Long Beginner-Friendly Explanation

Imagine you are teaching a small child how to make a sandwich.
If your instructions are unclear, the child gets confused.
If your instructions never end, the child never finishes.
If your instructions miss ingredients, the output is wrong.

Algorithms are the same.
They must be:

1. **Input-defined**: we know what data comes in.
2. **Output-defined**: we know what result should come out.
3. **Unambiguous**: each step has exactly one meaning.
4. **Finite**: algorithm must stop after finite steps.
5. **Effective**: every step must be executable.

### Step Checklist

1. Write input and output explicitly.
2. Rewrite vague words like "process properly" into exact actions.
3. Check that each loop has a stopping condition.
4. Test on normal and edge cases.

### Pseudocode Template

```text
CHECK_ALGORITHM(A)
  verify input definition
  verify output definition
  verify each step is precise
  verify termination
  verify expected result on tests
```

### Complexity Notes

- Time: depends on number of performed operations.
- Space: depends on temporary memory used.

## 2. Analysis of Algorithms

### Short Explanation

Algorithm analysis estimates resources used by an algorithm.

### Long Explanation

Raw runtime in seconds depends on machine speed.
But algorithm quality should not depend on one laptop model.
So we analyze growth with input size, usually using `n`.

We count key operations and build a function like `T(n)`.
Then we compare growth rates using asymptotic notation from
[Asymptotic Notation](../Glossary/complexity_analysis.md#4-asymptotic-notation).

### Practical Steps

1. Pick input size variable (`n`, `m`, `V`, `E`, etc.).
2. Count dominant operation frequency.
3. Build `T(n)`.
4. Keep highest-growth term for large `n`.

## 3. Asymptotic Analysis

### Short Explanation

Asymptotic analysis studies behavior when input size becomes very large.

### Long Explanation

If one algorithm does `3n^2 + 10n + 2` operations,
and another does `100n + 500`, the first may look okay for small `n`,
but for very large `n`, `n^2` growth becomes expensive.

This is why we focus on growth class, not tiny constants.

### Core Notations

1. **Big-O**: upper bound.
2. **Big-Omega**: lower bound.
3. **Big-Theta**: tight bound.

### Example

For `T(n) = 3n^2 + 5n + 7`, dominant term is `n^2`.
So `T(n) = Theta(n^2)`.

## 4. Best, Average, and Worst Case

### Short Explanation

These three views describe how good or bad performance can be.

### Long Explanation

Think of searching a name in a list:

1. Best case: name at first position.
2. Average case: name around the middle.
3. Worst case: name at end or missing.

Worst case gives reliability guarantees.
Average case gives practical expectation.
Best case gives optimistic lower bound.

### Quick Table

1. Best case: minimum work.
2. Average case: expected work.
3. Worst case: maximum work.

## 5. Performance Measurement

### Short Explanation

Empirical measurement checks practical behavior.

### Long Explanation

Theory and experiments should support each other.
For experiments:

1. Use multiple input sizes.
2. Use multiple input patterns.
3. Repeat runs and average.
4. Record runtime and memory.

Also note platform effects like CPU cache and compiler optimizations.

## 6. Time-Space Tradeoff

### Short Explanation

Sometimes we use extra memory to save time.

### Long Explanation

A child sorting cards can either:

1. repeatedly scan the table (less memory, more time), or
2. make helper groups by number (more memory, less time).

Algorithms do the same tradeoff.
See [Time-Space Tradeoff](../Glossary/complexity_analysis.md#7-time-space-tradeoff).

### Typical Examples

1. Hash table lookup vs linear scan.
2. Dynamic programming table vs plain recursion.
3. Prefix sums for fast range queries.

## 7. Analysis of Recursive Algorithms

Recursive algorithms call themselves on smaller inputs.
Their runtime is often expressed by a recurrence relation.

### 7.1 Substitution Method

#### Idea

Guess a bound, then prove by induction.

#### Example Sketch

For `T(n) = 2T(n/2) + n`, guess `T(n) = O(n log n)` and prove.

See [Substitution Method](../Glossary/recurrence_methods.md#2-substitution-method).

### 7.2 Recursion Tree Method

#### Idea

Expand recurrence as levels of a tree and sum work per level.

#### Example Sketch

For `T(n) = 2T(n/2) + n`, each level costs about `n`,
and there are `log n` levels, so total `O(n log n)`.

See [Recursion Tree Method](../Glossary/recurrence_methods.md#3-recursion-tree-method).

### 7.3 Master Theorem

#### Idea

Use formula rules for recurrences of form `T(n)=aT(n/b)+f(n)`.

#### Use Case

Fast, standard method when recurrence matches theorem format.

See [Master Theorem](../Glossary/recurrence_methods.md#4-master-theorem).

### General Recursive Analysis Workflow

1. Write recurrence and base case.
2. Solve using substitution, tree, or Master theorem.
3. Verify by substitution back into recurrence.

## 8. Algorithm Design Paradigms Overview

### Short Explanation

A paradigm is a general problem-solving style.

### Main Paradigms

1. Brute Force.
2. Divide and Conquer.
3. Greedy.
4. Dynamic Programming.
5. Backtracking.
6. Branch and Bound.
7. Randomized Methods (see
  [Randomized Algorithm](../Glossary/proofs_probability_lp.md#8-randomized-algorithm)).

### How to Choose a Paradigm

1. If structure splits naturally -> Divide and Conquer.
2. If local choices are globally valid -> Greedy.
3. If overlapping subproblems exist -> Dynamic Programming.

## 9. Worked Example: Recursive Factorial

### Problem

Compute `n!` recursively.

### Pseudocode

```text
FACTORIAL(n)
  if n <= 1
    return 1
  return n * FACTORIAL(n - 1)
```

### Trace for `n = 4`

1. `FACT(4) = 4 * FACT(3)`
2. `FACT(3) = 3 * FACT(2)`
3. `FACT(2) = 2 * FACT(1)`
4. `FACT(1) = 1`
5. Final: `4 * 3 * 2 * 1 = 24`

### Complexity

1. Time: `O(n)`.
2. Space: `O(n)` recursion stack.

## Unit 1 Summary

After this unit, you should be able to:

1. Define and validate algorithm quality.
2. Compare algorithms with asymptotic tools.
3. Analyze best, average, and worst cases.
4. Solve basic recurrences.
5. Choose an initial design paradigm for a new problem.
