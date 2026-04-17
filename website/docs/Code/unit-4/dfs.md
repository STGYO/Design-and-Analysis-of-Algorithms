# DFS

**Unit:** Unit 4 - Graph Algorithms

**Download C source:** [dfs.c](../../downloads/unit-4/dfs.c)

**Original location in repository:** `Unit4_Graph_Algorithms/dfs.c`

```c
/*
Depth First Search (recursive, C99)
Time: O(V + E)
Space: O(V)
Input example: 5 4\n0 1\n0 2\n1 3\n3 4\n0
Sample output: DFS traversal from 0
*/
#include <stdio.h>

#define MAXV 100
#define MAXE 1000

typedef struct Node { int v, next; } Node;

static int head[MAXV], vis[MAXV];
static Node ed[MAXE * 2];

static void dfs(int u) {
    vis[u] = 1;
    printf(" %d", u);
    for (int e = head[u]; e != -1; e = ed[e].next) {
        int v = ed[e].v;
        if (!vis[v]) dfs(v);
    }
}

int main(void) {
    int V, E, s, idx = 0;
    if (scanf("%d %d", &V, &E) != 2 || V <= 0 || V > MAXV || E < 0 || E > MAXE) return 1;
    for (int i = 0; i < V; i++) head[i] = -1;
    for (int i = 0; i < E; i++) {
        int u, v; scanf("%d %d", &u, &v);
        ed[idx] = (Node){v, head[u]}; head[u] = idx++;
        ed[idx] = (Node){u, head[v]}; head[v] = idx++;
    }
    scanf("%d", &s);
    printf("DFS:");
    dfs(s);
    printf("\n");
    return 0;
}
```
