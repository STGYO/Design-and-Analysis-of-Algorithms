# Recurrence Methods Glossary

Recurrence solving is used when an algorithm calls itself on smaller inputs.
This page explains the three core methods in beginner-friendly language.

## 1) What Is a Recurrence?

### Simple Explanation

A recurrence is an equation that says:
"Work for size `n` = work for smaller size + extra work done now."

### Formal Form

Typical form: `T(n) = aT(n/b) + f(n)`

- `a`: number of subproblems,
- `n/b`: size of each subproblem,
- `f(n)`: combining/dividing overhead.

### Mini Example

Merge sort:
`T(n)=2T(n/2)+n`
(two recursive calls on half-size arrays + linear merge work).

## 2) Substitution Method

### Simple Explanation

You guess the answer form, then prove it using induction.

### Step-by-Step

1. Guess a bound (for example `T(n)=O(n log n)`).
2. Substitute the guess into recurrence RHS.
3. Simplify and check if inequality holds for large `n`.
4. Prove base case and induction step.

### Mini Example Idea

For `T(n)=2T(n/2)+n`, guess `T(n)<=cn log n`.
After substitution and simplification, choose suitable constant `c`.

### Why This Matters

Substitution works even when no direct theorem applies.

### Common Mistakes

- Guessing too weak or too strong bound.
- Forgetting base case.
- Ignoring additive constants that matter in induction.

## 3) Recursion Tree Method

### Simple Explanation

Draw a tree of recursive calls and add cost level by level.

### How to Think

- Root = whole problem.
- Next level = subproblems created.
- Each level has total work.
- Total runtime = sum of all levels.

### Mini Example

For `T(n)=2T(n/2)+n`:

- Level 0 cost: `n`
- Level 1 total cost: `n`
- ...
- Number of levels: `log n`
Total: `n log n`.

### Why This Matters

Great for intuition and understanding where time is spent.

### Common Mistakes

- Counting levels incorrectly.
- Forgetting leaf-level cost.
- Summing geometric series incorrectly.

## 4) Master Theorem

### Simple Explanation

Master theorem is a shortcut for recurrences of form:
`T(n)=aT(n/b)+f(n)`.

### Core Comparison

Compare `f(n)` with `n^{log_b a}`.
That comparison tells which part dominates runtime.

## 4.1 Case 1

If `f(n)=O(n^{log_b a - e})` for some `e>0`:
`T(n)=Theta(n^{log_b a})`.

### Intuition

Recursive part dominates; extra work is smaller.

## 4.2 Case 2

If `f(n)=Theta(n^{log_b a} log^k n)`:
`T(n)=Theta(n^{log_b a} log^{k+1} n)`.

### Intuition

Both parts are balanced, causing one extra `log n` factor.

## 4.3 Case 3

If `f(n)=Omega(n^{log_b a + e})` and regularity holds:
`T(n)=Theta(f(n))`.

### Intuition

Non-recursive work dominates.

## 5) Regularity Condition (Case 3)

### Simple Explanation

Case 3 needs overhead not to fluctuate wildly across levels.

### Common Formal Form

`a f(n/b) <= c f(n)` for some constant `c < 1`.

### Why Needed

Prevents pathological functions from breaking the dominance argument.

## 6) When Master Theorem Does NOT Apply

- Recurrence not in `aT(n/b)+f(n)` form.
- Unequal subproblem sizes like `T(n)=T(n/3)+T(2n/3)+n`.
- Irregular terms such as `T(n)=2T(n/2)+n/log n` (needs advanced variants).

## 7) Choosing a Method Quickly

1. If recurrence matches standard form cleanly -> try Master theorem first.
2. If not, and structure is still regular -> recursion tree.
3. For custom bounds or tricky functions -> substitution.

## 8) Worked Mini Comparison

### Recurrence A

`T(n)=2T(n/2)+n`
`n^{log_2 2}=n`, so Case 2 -> `Theta(n log n)`.

### Recurrence B

`T(n)=T(n/2)+1`
Recursion depth is `log n`, each level constant -> `Theta(log n)`.

### Recurrence C

`T(n)=4T(n/2)+n`
`n^{log_2 4}=n^2`, and `f(n)=n` is smaller -> Case 1 -> `Theta(n^2)`.

## 9) Baby-Step Exam Template

When asked to solve a recurrence:

1. Write down `a`, `b`, `f(n)`.
2. Compute `n^{log_b a}`.
3. Compare growth with `f(n)`.
4. Pick method/case.
5. State final `Theta(...)` clearly.
6. Add one line of justification.

## Quick Memory Aid

- Substitution = "Guess + prove".
- Recursion tree = "Draw + sum".
- Master theorem = "Compare `f(n)` with critical power".
