# Assembly Line DP

**Unit:** Unit 3 - Greedy and Dynamic Programming

**Download C source:** [assembly_line_dp.c](../../downloads/unit-3/assembly_line_dp.c)

**Original location in repository:** `Unit3_Greedy_Dynamic/assembly_line_dp.c`

```c
/*
Assembly Line Scheduling (C99)
Time: O(n)
Space: O(n)
Input example:
4
4 5 3 2
2 10 1 4
0 7 4 5
0 9 2 8
10 12
18 7
Sample output: Minimum time: 35
*/
#include <stdio.h>

int main(void) {
    int n;
    int a1[200], a2[200], t1[200], t2[200], f1[200], f2[200];
    int e1, e2, x1, x2;

    if (scanf("%d", &n) != 1 || n <= 0 || n > 200) return 1;
    for (int i = 0; i < n; i++) scanf("%d", &a1[i]);
    for (int i = 0; i < n; i++) scanf("%d", &a2[i]);
    t1[0] = t2[0] = 0;
    for (int i = 1; i < n; i++) scanf("%d", &t1[i]);
    for (int i = 1; i < n; i++) scanf("%d", &t2[i]);
    scanf("%d %d", &e1, &e2);
    scanf("%d %d", &x1, &x2);

    f1[0] = e1 + a1[0];
    f2[0] = e2 + a2[0];
    for (int i = 1; i < n; i++) {
        int stay1 = f1[i - 1] + a1[i];
        int switch1 = f2[i - 1] + t2[i] + a1[i];
        f1[i] = stay1 < switch1 ? stay1 : switch1;

        int stay2 = f2[i - 1] + a2[i];
        int switch2 = f1[i - 1] + t1[i] + a2[i];
        f2[i] = stay2 < switch2 ? stay2 : switch2;
    }

    int ans1 = f1[n - 1] + x1;
    int ans2 = f2[n - 1] + x2;
    printf("Minimum time: %d\n", ans1 < ans2 ? ans1 : ans2);
    return 0;
}
```
