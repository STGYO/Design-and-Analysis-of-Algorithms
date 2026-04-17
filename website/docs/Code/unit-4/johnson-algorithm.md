# Johnson Algorithm

**Unit:** Unit 4 - Graph Algorithms

**Download C source:** [johnson_algorithm.c](../../downloads/unit-4/johnson_algorithm.c)

**Original location in repository:** `Unit4_Graph_Algorithms/johnson_algorithm.c`

```c
/*
Johnson Algorithm (educational C99 implementation)
Time: O(VE log V) with heap Dijkstra (here matrix-based Dijkstra for simplicity)
Space: O(V^2)
Input example: V E then edges u v w
Sample output: all pairs shortest distances matrix
*/
#include <stdio.h>
#include <limits.h>

#define MAXV 100
#define MAXE 5000
#define INF 1000000000

typedef struct { int u, v, w; } Edge;

int main(void) {
    int V, E;
    Edge edges[MAXE + MAXV];
    int h[MAXV + 1], d[MAXV], mat[MAXV][MAXV];

    if (scanf("%d %d", &V, &E) != 2 || V <= 0 || V > MAXV || E < 0 || E > MAXE) return 1;
    for (int i = 0; i < E; i++) scanf("%d %d %d", &edges[i].u, &edges[i].v, &edges[i].w);

    int s = V;
    for (int i = 0; i < V; i++) edges[E + i] = (Edge){s, i, 0};
    int totalE = E + V;

    for (int i = 0; i <= V; i++) h[i] = INF;
    h[s] = 0;
    for (int i = 0; i < V; i++) {
        for (int j = 0; j < totalE; j++) {
            int u = edges[j].u, v = edges[j].v, w = edges[j].w;
            if (h[u] < INF && h[u] + w < h[v]) h[v] = h[u] + w;
        }
    }

    for (int j = 0; j < totalE; j++) {
        int u = edges[j].u, v = edges[j].v, w = edges[j].w;
        if (h[u] < INF && h[u] + w < h[v]) { printf("Negative cycle detected\n"); return 0; }
    }

    for (int i = 0; i < V; i++) for (int j = 0; j < V; j++) mat[i][j] = (i == j ? 0 : INF);
    for (int i = 0; i < E; i++) {
        int u = edges[i].u, v = edges[i].v;
        int wprime = edges[i].w + h[u] - h[v];
        if (wprime < mat[u][v]) mat[u][v] = wprime;
    }

    for (int src = 0; src < V; src++) {
        int vis[MAXV] = {0};
        for (int i = 0; i < V; i++) d[i] = INF;
        d[src] = 0;

        for (int c = 0; c < V; c++) {
            int u = -1;
            for (int i = 0; i < V; i++) if (!vis[i] && (u == -1 || d[i] < d[u])) u = i;
            if (u == -1 || d[u] >= INF) break;
            vis[u] = 1;
            for (int v = 0; v < V; v++) if (mat[u][v] < INF && d[u] + mat[u][v] < d[v]) d[v] = d[u] + mat[u][v];
        }

        for (int v = 0; v < V; v++) {
            if (d[v] >= INF) printf("INF%c", v + 1 == V ? '\n' : ' ');
            else {
                int orig = d[v] - h[src] + h[v];
                printf("%d%c", orig, v + 1 == V ? '\n' : ' ');
            }
        }
    }

    return 0;
}
```
