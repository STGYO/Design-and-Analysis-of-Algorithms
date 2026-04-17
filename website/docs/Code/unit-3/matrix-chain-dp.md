# Matrix Chain DP

**Unit:** Unit 3 - Greedy and Dynamic Programming

**Download C source:** [matrix_chain_dp.c](../../downloads/unit-3/matrix_chain_dp.c)

**Original location in repository:** `Unit3_Greedy_Dynamic/matrix_chain_dp.c`

```c
/*
Matrix Chain Multiplication DP (C99)
Time: O(n^3)
Space: O(n^2)
Input example: 5\n40 20 30 10 30
Sample output: Minimum multiplications: 26000
*/
#include <stdio.h>
#include <limits.h>

int main(void) {
    int n, p[205], m[205][205];
    if (scanf("%d", &n) != 1 || n < 2 || n > 200) return 1;
    for (int i = 0; i < n; i++) scanf("%d", &p[i]);

    for (int i = 1; i < n; i++) m[i][i] = 0;
    for (int L = 2; L < n; L++) {
        for (int i = 1; i < n - L + 1; i++) {
            int j = i + L - 1;
            m[i][j] = INT_MAX;
            for (int k = i; k < j; k++) {
                int q = m[i][k] + m[k + 1][j] + p[i - 1] * p[k] * p[j];
                if (q < m[i][j]) m[i][j] = q;
            }
        }
    }

    printf("Minimum multiplications: %d\n", m[1][n - 1]);
    return 0;
}
```
