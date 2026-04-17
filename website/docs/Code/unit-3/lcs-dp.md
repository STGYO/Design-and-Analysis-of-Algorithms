# LCS DP

**Unit:** Unit 3 - Greedy and Dynamic Programming

**Download C source:** [lcs_dp.c](../../downloads/unit-3/lcs_dp.c)

**Original location in repository:** `Unit3_Greedy_Dynamic/lcs_dp.c`

```c
/*
Longest Common Subsequence DP (C99)
Time: O(nm)
Space: O(nm)
Input example: AGGTAB GXTXAYB
Sample output: LCS length: 4
*/
#include <stdio.h>
#include <string.h>

int main(void) {
    char a[1001], b[1001];
    if (scanf("%1000s %1000s", a, b) != 2) return 1;
    int n = (int)strlen(a), m = (int)strlen(b);
    static int dp[1001][1001];

    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            if (a[i - 1] == b[j - 1]) dp[i][j] = dp[i - 1][j - 1] + 1;
            else dp[i][j] = dp[i - 1][j] > dp[i][j - 1] ? dp[i - 1][j] : dp[i][j - 1];
        }
    }

    printf("LCS length: %d\n", dp[n][m]);
    return 0;
}
```
