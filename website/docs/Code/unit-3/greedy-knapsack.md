# Greedy Knapsack

**Unit:** Unit 3 - Greedy and Dynamic Programming

**Download C source:** [greedy_knapsack.c](../../downloads/unit-3/greedy_knapsack.c)

**Original location in repository:** `Unit3_Greedy_Dynamic/greedy_knapsack.c`

```c
/*
Fractional Knapsack (Greedy, C99)
Time: O(n^2) (bubble sort by ratio)
Space: O(n)
Input example: 3\n60 10\n100 20\n120 30\n50
Sample output: Maximum value: 240.00
*/
#include <stdio.h>

typedef struct { double v, w, r; } Item;

int main(void) {
    int n;
    double cap;
    Item it[200];
    if (scanf("%d", &n) != 1 || n <= 0 || n > 200) return 1;
    for (int i = 0; i < n; i++) {
        scanf("%lf %lf", &it[i].v, &it[i].w);
        it[i].r = it[i].v / it[i].w;
    }
    scanf("%lf", &cap);

    for (int i = 0; i < n - 1; i++)
        for (int j = 0; j < n - i - 1; j++)
            if (it[j].r < it[j + 1].r) { Item t = it[j]; it[j] = it[j + 1]; it[j + 1] = t; }

    double ans = 0.0;
    for (int i = 0; i < n && cap > 0; i++) {
        if (it[i].w <= cap) { ans += it[i].v; cap -= it[i].w; }
        else { ans += it[i].r * cap; cap = 0; }
    }

    printf("Maximum value: %.2f\n", ans);
    return 0;
}
```
