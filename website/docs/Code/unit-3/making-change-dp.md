# Making Change DP

**Unit:** Unit 3 - Greedy and Dynamic Programming

**Download C source:** [making_change_dp.c](../../downloads/unit-3/making_change_dp.c)

**Original location in repository:** `Unit3_Greedy_Dynamic/making_change_dp.c`

```c
/*
Making Change (Minimum Coins, DP, C99)
Time: O(n * amount)
Space: O(amount)
Input example: 3\n1 3 4\n6
Sample output: Minimum coins: 2
*/
#include <stdio.h>
#include <limits.h>

int main(void) {
    int n, amount, c[100], dp[10001];
    if (scanf("%d", &n) != 1 || n <= 0 || n > 100) return 1;
    for (int i = 0; i < n; i++) scanf("%d", &c[i]);
    scanf("%d", &amount);
    if (amount < 0 || amount > 10000) return 1;

    dp[0] = 0;
    for (int s = 1; s <= amount; s++) dp[s] = INT_MAX / 2;
    for (int s = 1; s <= amount; s++) {
        for (int i = 0; i < n; i++) if (c[i] <= s && dp[s - c[i]] + 1 < dp[s]) dp[s] = dp[s - c[i]] + 1;
    }

    printf("Minimum coins: %d\n", dp[amount] >= INT_MAX/4 ? -1 : dp[amount]);
    return 0;
}
```
