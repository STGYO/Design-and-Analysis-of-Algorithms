# Question 2: Minimum Notes for Target Transaction Amount Using Unit-3 Dynamic Programming

## Problem Interpretation
The system must form an exact target amount `T` using the **minimum number of notes** from an arbitrary denomination set.

This is the **Making Change (Minimum Coins/Notes)** problem from Unit 3 Dynamic Programming.

---

## (a) Suitable Algorithmic Strategy
Use **Dynamic Programming (Tabulation)**.

Define state:
- `dp[x] = minimum notes required to construct amount x`

To reconstruct exact notes used, also store:
- `pick[x] = denomination chosen last to reach optimal dp[x]`

---

## (b) Why DP over Greedy + Time Complexity

### Why greedy may fail for arbitrary denominations
Greedy chooses the largest denomination first, but that local choice is not always globally optimal for non-canonical sets.

Example:
- Denominations: `{1, 3, 4}`
- Target: `6`
- Greedy: `4 + 1 + 1` -> `3` notes
- Optimal: `3 + 3` -> `2` notes

So to **guarantee** minimum note count, use DP.

### DP recurrence from Unit 3
For every amount `x`:

`dp[x] = 1 + min(dp[x - d])` for all denominations `d <= x`

### Complexity
Let:
- `n` = number of denominations
- `T` = target amount

Then:
- **Time:** `O(n * T)`
- **Space:** `O(T)`

This matches the Unit 3 making-change complexity in the codebase.

---

## (c) State-Table Trace and Reconstruction Logic

### Recurrence and Base
- `dp[0] = 0`
- `dp[x] = INF` initially for `x > 0`
- For each `x = 1..T`, try each denomination `d`:
  - if `d <= x` and `dp[x - d] + 1 < dp[x]`, update:
    - `dp[x] = dp[x - d] + 1`
    - `pick[x] = d`

If `dp[T]` remains INF, exact construction is impossible.

### Example trace
Denominations: `{1, 3, 4}`, Target `T = 6`

| Amount x | dp[x] (min notes) | pick[x] (last note) |
|---|---:|---:|
| 0 | 0 | - |
| 1 | 1 | 1 |
| 2 | 2 | 1 |
| 3 | 1 | 3 |
| 4 | 1 | 4 |
| 5 | 2 | 1 (or 4) |
| 6 | 2 | 3 |

Reconstruction from `T = 6`:
- `pick[6] = 3` -> remaining `3`
- `pick[3] = 3` -> remaining `0`

Exact optimal combination: `3 + 3` (2 notes).

### C Implementation (state table + reconstruction)

```c
#include <stdio.h>
#include <limits.h>

int main(void) {
    int n, T;
    int den[100];

    // Input format:
    // n
    // d1 d2 ... dn
    // T
    if (scanf("%d", &n) != 1 || n <= 0 || n > 100) return 1;
    for (int i = 0; i < n; i++) scanf("%d", &den[i]);
    if (scanf("%d", &T) != 1 || T < 0 || T > 10000) return 1;

    static int dp[10001];
    static int pick[10001];

    const int INF = INT_MAX / 4;

    dp[0] = 0;
    pick[0] = -1;
    for (int x = 1; x <= T; x++) {
        dp[x] = INF;
        pick[x] = -1;
    }

    // Fill DP states
    for (int x = 1; x <= T; x++) {
        for (int i = 0; i < n; i++) {
            int d = den[i];
            if (d <= x && dp[x - d] + 1 < dp[x]) {
                dp[x] = dp[x - d] + 1;
                pick[x] = d;
            }
        }
    }

    // Print state table
    printf("State Table:\n");
    printf("Amount  MinNotes  Pick\n");
    for (int x = 0; x <= T; x++) {
        if (dp[x] >= INF / 2) printf("%6d  %8s  %4d\n", x, "INF", pick[x]);
        else printf("%6d  %8d  %4d\n", x, dp[x], pick[x]);
    }

    // Final result and reconstruction
    if (dp[T] >= INF / 2) {
        printf("\nMinimum notes: -1 (exact amount cannot be formed)\n");
        return 0;
    }

    printf("\nMinimum notes: %d\n", dp[T]);
    printf("Notes used: ");

    int cur = T;
    int first = 1;
    while (cur > 0) {
        int d = pick[cur];
        if (!first) printf(" + ");
        printf("%d", d);
        first = 0;
        cur -= d;
    }
    printf("\n");

    return 0;
}
```

### Sample Input

```text
3
1 3 4
6
```

### Sample Output

```text
State Table:
Amount  MinNotes  Pick
    0         0    -1
    1         1     1
    2         2     1
    3         1     3
    4         1     4
    5         2     1
    6         2     3

Minimum notes: 2
Notes used: 3 + 3
```

---

## Conclusion
From Unit 3 content, **Dynamic Programming for Making Change** is the correct strategy to guarantee minimum note count for arbitrary denominations. It runs in `O(nT)` time, builds a state table, and with `pick[]` support it reconstructs the exact optimal note combination.
