# Floyd Warshall

**Unit:** Unit 4 - Graph Algorithms

**Download C source:** [floyd_warshall.c](../../downloads/unit-4/floyd_warshall.c)

**Original location in repository:** `Unit4_Graph_Algorithms/floyd_warshall.c`

```c
/*
Floyd-Warshall (C99)
Time: O(V^3)
Space: O(V^2)
Input example: n and n x n matrix (use large value for INF)
Sample output: all-pairs shortest path matrix
*/
#include <stdio.h>

#define MAXV 100
#define INF 1000000000

int main(void) {
    int n, d[MAXV][MAXV];
    if (scanf("%d", &n) != 1 || n <= 0 || n > MAXV) return 1;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) scanf("%d", &d[i][j]);

    for (int k = 0; k < n; k++)
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++)
                if (d[i][k] < INF && d[k][j] < INF && d[i][k] + d[k][j] < d[i][j])
                    d[i][j] = d[i][k] + d[k][j];

    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) printf("%d%c", d[i][j], j + 1 == n ? '\n' : ' ');
    }
    return 0;
}
```
