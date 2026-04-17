# Complexity Analysis Glossary

This file explains complexity in very simple language first, then in formal terms.
If you are new, read the "Simple Explanation" lines before the formal ones.

## 1) Input Size

### Simple Explanation

Input size is "how big the problem is".
If you sort 5 numbers, the size is 5. If you sort 5000 numbers, the size is 5000.

### Formal Meaning

We denote input size by `n` (or sometimes `m`, `V`, `E` based on context).
Complexity is written as a function of this size.

### Mini Example

If algorithm A does about `2n` steps and B does about `n^2` steps:

- at `n=10`, both can feel okay,
- at `n=100000`, `n^2` becomes huge.

### Why This Matters

Without defining input size clearly, complexity statements are meaningless.

## 2) Time Complexity

### Simple Explanation

Time complexity tells how fast the number of operations grows when input grows.
It is not exact clock time, but growth behavior.

### Formal Meaning

Time complexity is the asymptotic number of primitive operations as a function of input size.

### Mini Example

Loop from `i=1` to `n` doing constant work each iteration -> about `n` operations -> linear time.

### Common Mistakes

- Confusing exact runtime on one machine with asymptotic growth.
- Ignoring dominant term and obsessing over tiny constants.

## 3) Space Complexity

### Simple Explanation

Space complexity tells how much extra memory the algorithm needs.
Think of it like extra boxes used while solving the task.

### Formal Meaning

Space complexity is the asymptotic extra memory used beyond input storage.

### Mini Example

Merge sort uses temporary arrays -> extra memory grows with `n`.
Selection sort sorts in place -> very little extra memory.

### Why This Matters

Memory limits are real in embedded systems, mobile devices, and large-scale processing.

## 4) Asymptotic Notation

Asymptotic notation describes growth for very large input sizes.

### 4.1 Big-O

#### Simple Explanation

Big-O is an upper limit: "the algorithm will not grow faster than this class" (up to constants).

#### Formal Meaning

`f(n) = O(g(n))` if there exist constants `c>0`, `n0` such that
`0 <= f(n) <= c*g(n)` for all `n >= n0`.

#### Mini Example

`3n^2 + 5n + 7 = O(n^2)`.

### 4.2 Big-Omega

#### Simple Explanation

Big-Omega is a lower limit: "the algorithm needs at least this much growth".

#### Formal Meaning

`f(n) = Omega(g(n))` if there exist constants `c>0`, `n0` such that
`0 <= c*g(n) <= f(n)` for all `n >= n0`.

#### Mini Example

`3n^2 + 5n + 7 = Omega(n^2)`.

### 4.3 Big-Theta

#### Simple Explanation

Big-Theta is a tight bound: both upper and lower are same growth class.

#### Formal Meaning

`f(n) = Theta(g(n))` if `f(n)` is both `O(g(n))` and `Omega(g(n))`.

#### Mini Example

`3n^2 + 5n + 7 = Theta(n^2)`.

### Common Mistakes with Notation

- Writing `O` when you mean exact equality.
- Saying "this is the runtime" without mentioning best/average/worst case context.

## 5) Best, Average, and Worst Case

### Best Case

#### Simple Explanation

Luckiest input for that size.

#### Example

Linear search finding item at first position.

### Average Case

#### Simple Explanation

Expected behavior over input distribution.

#### Example

Linear search on random position in array has average around middle scans.

### Worst Case

#### Simple Explanation

Most difficult input for that size.

#### Example

Linear search when item is absent or at last position.

### Why All Three Matter

Worst case gives guarantee, average case gives practical expectation, best case shows optimistic floor.

## 6) Amortized Complexity

### Simple Explanation

Sometimes one operation is expensive, but many operations together are cheap on average.

### Formal Meaning

Amortized analysis bounds average cost per operation over a sequence of operations.

### Mini Example

Dynamic array append: occasional resize is costly, but average append is constant time.

## 7) Time-Space Tradeoff

### Simple Explanation

You can save time by using more memory, or save memory by spending more time.

### Mini Examples

- Hash table lookup is fast but uses extra space.
- Recomputing values uses less space but more time.
- DP table stores sub-results to avoid recomputation.

### Common Mistakes

- Assuming fastest-time algorithm is always best.
- Ignoring memory constraints of the real system.

## 8) Dominant Term Rule

### Simple Explanation

For very large `n`, the highest-growth term dominates.

### Mini Example

`T(n)=4n^2+100n+9` behaves like `n^2` for large `n`.

### Why This Matters

It helps simplify analysis and compare algorithms quickly.

## 9) Practical Notes for Students

1. Always define input size first.
2. Specify whether complexity is best/average/worst case.
3. Mention both time and space if asked.
4. Write asymptotic class cleanly (`O`, `Omega`, `Theta`).
5. Add one mini example in exam answers for clarity.

## Quick Memory Aid

- `O` -> "at most"
- `Omega` -> "at least"
- `Theta` -> "exact class (tight)"
- Time-space tradeoff -> "speed vs memory"
