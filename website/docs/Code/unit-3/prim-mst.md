# Prim MST

**Unit:** Unit 3 - Greedy and Dynamic Programming

**Download C source:** [prim_mst.c](../../downloads/unit-3/prim_mst.c)

**Original location in repository:** `Unit3_Greedy_Dynamic/prim_mst.c`

```c
/*
Prim MST (adjacency matrix, C99)
Time: O(V^2)
Space: O(V^2)
Input example: 5 then 5x5 matrix
Sample output: MST weight: <value>
*/
#include <stdio.h>
#include <limits.h>

#define MAXV 100

int main(void) {
    int n, g[MAXV][MAXV];
    if (scanf("%d", &n) != 1 || n <= 0 || n > MAXV) return 1;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) scanf("%d", &g[i][j]);

    int key[MAXV], inMST[MAXV] = {0};
    for (int i = 0; i < n; i++) key[i] = INT_MAX;
    key[0] = 0;
    int total = 0;

    for (int c = 0; c < n; c++) {
        int u = -1;
        for (int v = 0; v < n; v++) if (!inMST[v] && (u == -1 || key[v] < key[u])) u = v;
        inMST[u] = 1;
        total += key[u];
        for (int v = 0; v < n; v++) {
            if (g[u][v] && !inMST[v] && g[u][v] < key[v]) key[v] = g[u][v];
        }
    }

    printf("MST weight: %d\n", total);
    return 0;
}
```
