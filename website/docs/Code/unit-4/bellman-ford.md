# Bellman Ford

**Unit:** Unit 4 - Graph Algorithms

**Download C source:** [bellman_ford.c](../../downloads/unit-4/bellman_ford.c)

**Original location in repository:** `Unit4_Graph_Algorithms/bellman_ford.c`

```c
/*
Bellman-Ford (C99)
Time: O(VE)
Space: O(V)
Input example: 5 8 0\n0 1 -1\n0 2 4\n1 2 3\n1 3 2\n1 4 2\n3 2 5\n3 1 1\n4 3 -3
Sample output: distances from source
*/
#include <stdio.h>
#include <limits.h>

#define MAXV 200
#define MAXE 5000

typedef struct { int u, v, w; } Edge;

int main(void) {
    int V, E, s;
    Edge edges[MAXE];
    int d[MAXV];
    if (scanf("%d %d %d", &V, &E, &s) != 3 || V <= 0 || V > MAXV || E < 0 || E > MAXE) return 1;
    for (int i = 0; i < E; i++) scanf("%d %d %d", &edges[i].u, &edges[i].v, &edges[i].w);

    for (int i = 0; i < V; i++) d[i] = INT_MAX / 4;
    d[s] = 0;

    for (int i = 1; i < V; i++) {
        for (int j = 0; j < E; j++) {
            int u = edges[j].u, v = edges[j].v, w = edges[j].w;
            if (d[u] < INT_MAX / 8 && d[u] + w < d[v]) d[v] = d[u] + w;
        }
    }

    for (int j = 0; j < E; j++) {
        int u = edges[j].u, v = edges[j].v, w = edges[j].w;
        if (d[u] < INT_MAX / 8 && d[u] + w < d[v]) { printf("Negative cycle detected\n"); return 0; }
    }

    for (int i = 0; i < V; i++) printf("dist[%d] = %d\n", i, d[i]);
    return 0;
}
```
