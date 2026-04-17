# Question 1: DNA Strand Similarity Using Unit-3 Dynamic Programming

## Problem Interpretation
For two DNA strands `S1` and `S2`, the phrase "longest discontinuous shared sequence" matches the **Longest Common Subsequence (LCS)** problem from Unit 3.

A subsequence:
- keeps relative order of characters,
- does not require characters to be adjacent.

So this directly models evolutionary similarity where matching bases can be separated by gaps.

---

## (a) Suitable Algorithmic Strategy
Use **Dynamic Programming (Tabulation)** for LCS.

### Why this strategy fits
- We need character-by-character comparison of prefixes of both strands.
- LCS has overlapping subproblems, so repeated recursive work can be avoided.
- DP computes each state once, instead of generating all subsequences (which is exponential).

Define state:

`dp[i][j] = length of LCS between S1[0..i-1] and S2[0..j-1]`

---

## (b) Justification and Time Complexity
This is the same Unit-3 LCS table approach (`O(nm)`), where `n = |S1|` and `m = |S2|`.

### Operations
- Build a `(n+1) x (m+1)` table.
- Each cell is filled once using constant-time checks:
  - character comparison,
  - either diagonal + 1 or max of top/left.

### Complexity
- **Time:** `O(nm)`
- **Space:** `O(nm)`

This is efficient compared to brute force subsequence generation (`2^n`/`2^m` scale behavior).

---

## (c) Recurrence Relation and State-Matrix Implementation

### Recurrence (Unit-3 LCS)

Base:
- `dp[0][j] = 0` for all `j`
- `dp[i][0] = 0` for all `i`

Transition:
- If `S1[i-1] == S2[j-1]`:
  - `dp[i][j] = dp[i-1][j-1] + 1`
- Else:
  - `dp[i][j] = max(dp[i-1][j], dp[i][j-1])`

Final answer:
- `dp[n][m]`

### C Implementation (with DP state matrix display)

```c
#include <stdio.h>
#include <string.h>

int main(void) {
    char s1[1001], s2[1001];

    // Input: two DNA strings, e.g., ACGTAC AGCTAAC
    if (scanf("%1000s %1000s", s1, s2) != 2) return 1;

    int n = (int)strlen(s1);
    int m = (int)strlen(s2);

    static int dp[1001][1001];

    // Fill DP table
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            if (s1[i - 1] == s2[j - 1]) {
                dp[i][j] = dp[i - 1][j - 1] + 1;
            } else {
                dp[i][j] = (dp[i - 1][j] > dp[i][j - 1]) ? dp[i - 1][j] : dp[i][j - 1];
            }
        }
    }

    printf("LCS length: %d\n", dp[n][m]);

    // Display DP state matrix
    printf("\nDP State Matrix (rows: S1 prefix, cols: S2 prefix):\n\n");

    // Header row
    printf("    - ");
    for (int j = 1; j <= m; j++) {
        printf(" %c ", s2[j - 1]);
    }
    printf("\n");

    for (int i = 0; i <= n; i++) {
        if (i == 0) printf("- ");
        else printf("%c ", s1[i - 1]);

        for (int j = 0; j <= m; j++) {
            printf("%2d ", dp[i][j]);
        }
        printf("\n");
    }

    return 0;
}
```

### Sample Input

```text
ACGTAC AGCTAAC
```

### Sample Output

```text
LCS length: 5

DP State Matrix (rows: S1 prefix, cols: S2 prefix):

    -  A  G  C  T  A  A  C
-  0  0  0  0  0  0  0  0
A  0  1  1  1  1  1  1  1
C  0  1  1  2  2  2  2  2
G  0  1  2  2  2  2  2  2
T  0  1  2  2  3  3  3  3
A  0  1  2  2  3  4  4  4
C  0  1  2  3  3  4  4  5
```

---

## Conclusion
From Unit 3, the correct strategy is **LCS using Dynamic Programming**. It avoids exponential subsequence generation, runs in `O(nm)` time, and naturally provides a full state matrix showing how shared sequence length evolves for every prefix pair.
