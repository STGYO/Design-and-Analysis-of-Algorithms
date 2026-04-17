# Dijkstra

**Unit:** Unit 4 - Graph Algorithms

**Download C source:** [dijkstra.c](../../downloads/unit-4/dijkstra.c)

**Original location in repository:** `Unit4_Graph_Algorithms/dijkstra.c`

```c
/*
Dijkstra (adjacency matrix, C99)
Time: O(V^2)
Space: O(V)
Input example: 5 then 5x5 matrix then source
Sample output: shortest distances
*/
#include <stdio.h>
#include <limits.h>

#define MAXV 100

int main(void) {
    int n, g[MAXV][MAXV], s;
    int dist[MAXV], vis[MAXV] = {0};
    if (scanf("%d", &n) != 1 || n <= 0 || n > MAXV) return 1;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) scanf("%d", &g[i][j]);
    scanf("%d", &s);

    for (int i = 0; i < n; i++) dist[i] = INT_MAX / 4;
    dist[s] = 0;

    for (int c = 0; c < n; c++) {
        int u = -1;
        for (int i = 0; i < n; i++) if (!vis[i] && (u == -1 || dist[i] < dist[u])) u = i;
        if (u == -1) break;
        vis[u] = 1;
        for (int v = 0; v < n; v++) {
            if (g[u][v] > 0 && !vis[v] && dist[u] + g[u][v] < dist[v]) dist[v] = dist[u] + g[u][v];
        }
    }

    for (int i = 0; i < n; i++) printf("dist[%d] = %d\n", i, dist[i]);
    return 0;
}
```
