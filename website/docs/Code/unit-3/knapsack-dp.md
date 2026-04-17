# Knapsack DP

**Unit:** Unit 3 - Greedy and Dynamic Programming

**Download C source:** [knapsack_dp.c](../../downloads/unit-3/knapsack_dp.c)

**Original location in repository:** `Unit3_Greedy_Dynamic/knapsack_dp.c`

```c
/*
0/1 Knapsack DP (C99)
Time: O(nW)
Space: O(nW)
Input example: 3 50\n60 10\n100 20\n120 30
Sample output: Maximum value: 220
*/
#include <stdio.h>

int main(void) {
    int n, W;
    int val[200], wt[200], dp[201][2001];
    if (scanf("%d %d", &n, &W) != 2 || n <= 0 || n > 200 || W < 0 || W > 2000) return 1;
    for (int i = 1; i <= n; i++) scanf("%d %d", &val[i], &wt[i]);

    for (int i = 0; i <= n; i++) dp[i][0] = 0;
    for (int w = 0; w <= W; w++) dp[0][w] = 0;

    for (int i = 1; i <= n; i++) {
        for (int w = 0; w <= W; w++) {
            dp[i][w] = dp[i - 1][w];
            if (wt[i] <= w) {
                int cand = val[i] + dp[i - 1][w - wt[i]];
                if (cand > dp[i][w]) dp[i][w] = cand;
            }
        }
    }

    printf("Maximum value: %d\n", dp[n][W]);
    return 0;
}
```
