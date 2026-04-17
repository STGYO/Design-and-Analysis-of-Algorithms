# Ford Fulkerson

**Unit:** Unit 4 - Graph Algorithms

**Download C source:** [ford_fulkerson.c](../../downloads/unit-4/ford_fulkerson.c)

**Original location in repository:** `Unit4_Graph_Algorithms/ford_fulkerson.c`

```c
/*
Ford-Fulkerson using Edmonds-Karp BFS (C99)
Time: O(VE^2)
Space: O(V^2)
Input example: 6 then 6x6 capacity matrix then source sink
Sample output: Max flow: 23 (for standard sample graph)
*/
#include <stdio.h>
#include <string.h>

#define MAXV 100

static int bfs(int r[][MAXV], int n, int s, int t, int parent[]) {
    int q[MAXV], front = 0, rear = 0, vis[MAXV] = {0};
    q[rear++] = s; vis[s] = 1; parent[s] = -1;
    while (front < rear) {
        int u = q[front++];
        for (int v = 0; v < n; v++) {
            if (!vis[v] && r[u][v] > 0) {
                q[rear++] = v;
                parent[v] = u;
                vis[v] = 1;
            }
        }
    }
    return vis[t];
}

int main(void) {
    int n, cap[MAXV][MAXV], r[MAXV][MAXV], s, t;
    int parent[MAXV];
    if (scanf("%d", &n) != 1 || n <= 0 || n > MAXV) return 1;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) scanf("%d", &cap[i][j]);
    scanf("%d %d", &s, &t);

    memcpy(r, cap, sizeof(cap));
    int maxflow = 0;

    while (bfs(r, n, s, t, parent)) {
        int path_flow = 1000000000;
        for (int v = t; v != s; v = parent[v]) {
            int u = parent[v];
            if (r[u][v] < path_flow) path_flow = r[u][v];
        }
        for (int v = t; v != s; v = parent[v]) {
            int u = parent[v];
            r[u][v] -= path_flow;
            r[v][u] += path_flow;
        }
        maxflow += path_flow;
    }

    printf("Max flow: %d\n", maxflow);
    return 0;
}
```
