# Unit 2 Notes - Sorting, Searching, and Divide & Conquer

## Why This Unit Matters

In real software, a lot of work is simply:

1. putting data in order (sorting), and
2. finding data quickly (searching).

This unit teaches foundational algorithms for both.

## 1. Sorting Algorithms

## 1.1 Selection Sort

### Short Explanation

Find the smallest element and put it in front, again and again.

### Long Explanation

Think of arranging toys by size.
At each step, pick the smallest toy from unsorted toys,
and place it at the next correct position.

### Algorithm Steps

1. Start from index `i = 0`.
2. Find minimum from `i` to end.
3. Swap that minimum with `A[i]`.
4. Repeat for `i+1`.

### Pseudocode

```text
for i = 0 to n - 2
  minIndex = i
  for j = i + 1 to n - 1
    if A[j] < A[minIndex]
      minIndex = j
  swap(A[i], A[minIndex])
```

### Complexity

1. Time: `O(n^2)` in best, average, and worst cases.
2. Space: `O(1)`.

### Small Example

Input: `[64, 25, 12, 22, 11]`
After first pass, `11` goes to front.

## 1.2 Bubble Sort

### Short Explanation

Repeatedly compare neighbors and swap if out of order.

### Long Explanation

Large elements "bubble" to the right end each pass.
If no swap occurs in a pass, array is already sorted.

### Pseudocode

```text
repeat for each pass
  swapped = false
  for j = 0 to n - 2
    if A[j] > A[j + 1]
      swap(A[j], A[j + 1])
      swapped = true
  if swapped == false
    break
```

### Complexity

1. Best: `O(n)` with early stop.
2. Average/Worst: `O(n^2)`.
3. Space: `O(1)`.

## 1.3 Insertion Sort

### Short Explanation

Build sorted part one element at a time.

### Long Explanation

Like arranging playing cards in your hand.
Take next card and insert into correct place in sorted part.

### Pseudocode

```text
for i = 1 to n - 1
  key = A[i]
  j = i - 1
  while j >= 0 and A[j] > key
    A[j + 1] = A[j]
    j = j - 1
  A[j + 1] = key
```

### Complexity

1. Best: `O(n)` (already sorted).
2. Average/Worst: `O(n^2)`.
3. Space: `O(1)`.

## 1.4 Counting Sort

### Short Explanation

Count how many times each value appears, then rebuild sorted output.

### Long Explanation

Counting sort is not comparison-based.
It is very fast when values are integers in a small range.

### Steps

1. Create count array for value range.
2. Count occurrences.
3. Convert counts to positions.
4. Place elements in output array.

### Complexity

1. Time: `O(n + k)` where `k` is value range size.
2. Space: `O(n + k)`.

## 2. Searching Algorithms

## 2.1 Linear Search

### Idea

Check elements one by one until found.

### Complexity

1. Best: `O(1)`.
2. Worst: `O(n)`.
3. Space: `O(1)`.

## 2.2 Binary Search

### Idea

Works only on sorted array.
Compare middle element and discard half each step.

### Pseudocode

```text
low = 0, high = n - 1
while low <= high
  mid = (low + high) / 2
  if A[mid] == key return mid
  else if A[mid] < key low = mid + 1
  else high = mid - 1
return not found
```

### Complexity

1. Time: `O(log n)`.
2. Space: `O(1)` iterative.

## 3. Divide and Conquer Algorithms

Divide and Conquer means:

1. divide problem into smaller subproblems,
2. solve recursively,
3. combine sub-results.

## 3.1 Merge Sort

### Key Idea

Split array into halves, sort each half, merge sorted halves.

### Complexity

1. Time: `O(n log n)`.
2. Space: `O(n)`.

### Recurrence

`T(n) = 2T(n/2) + O(n)`.

## 3.2 Quick Sort

### Key Idea

Choose pivot, partition into smaller and larger sides,
then recursively sort both sides.

### Complexity

1. Best/Average: `O(n log n)`.
2. Worst: `O(n^2)` (bad pivot repeatedly).
3. Space: recursion stack, average `O(log n)`.

## 3.3 Matrix Multiplication (Classical)

For two `n x n` matrices, triple loop multiplies rows and columns.

### Complexity

1. Time: `O(n^3)`.
2. Space: depends on output and temp storage.

## 3.4 Strassen Matrix Multiplication

### Idea

Strassen reduces number of recursive multiplications from 8 to 7.

### Complexity

1. Time: approximately `O(n^2.807)`.
2. Better asymptotically than classical method for large `n`.

## 4. Recurrence Solving Techniques

For divide-and-conquer recurrences, use:

1. [Substitution Method](../Glossary/recurrence_methods.md#2-substitution-method).
2. [Recursion Tree Method](../Glossary/recurrence_methods.md#3-recursion-tree-method).
3. [Master Theorem](../Glossary/recurrence_methods.md#4-master-theorem).

## 5. Binary Search Tree (BST)

### Short Explanation

A BST stores keys so left child is smaller and right child is larger.

### Detailed Explanation

Because keys are ordered by structure,
search can move left or right instead of scanning every node.

### Core Operations

1. Search.
2. Insert.
3. Delete.
4. Inorder traversal (gives sorted order).

### Complexity

1. `O(h)` per operation, where `h` is tree height.
2. Balanced BST: `h = O(log n)`.
3. Skewed BST: `h = O(n)`.

## 6. Worked Example (Insertion Sort)

Input: `[5, 2, 4, 6, 1, 3]`

1. Start sorted part `[5]`.
2. Insert `2` -> `[2, 5]`.
3. Insert `4` -> `[2, 4, 5]`.
4. Continue until full sorted array:
   `[1, 2, 3, 4, 5, 6]`.

## Unit 2 Summary

After this unit, you should be able to:

1. Explain and implement standard sorting algorithms.
2. Choose search technique based on data conditions.
3. Apply divide-and-conquer thinking and recurrences.
4. Understand BST operations and performance impact of tree shape.
