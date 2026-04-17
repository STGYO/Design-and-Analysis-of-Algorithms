# BFS

**Unit:** Unit 4 - Graph Algorithms

**Download C source:** [bfs.c](../../downloads/unit-4/bfs.c)

**Original location in repository:** `Unit4_Graph_Algorithms/bfs.c`

```c
/*
Breadth First Search (C99)
Time: O(V + E)
Space: O(V)
Input example: 5 5\n0 1\n0 2\n1 3\n2 3\n3 4\n0
Sample output: BFS: 0 2 1 3 4 (order may vary)
*/
#include <stdio.h>

#define MAXV 100
#define MAXE 1000

typedef struct Node { int v, next; } Node;

int main(void) {
    int V, E, s;
    int head[MAXV], vis[MAXV] = {0}, q[MAXV], front = 0, rear = 0, idx = 0;
    Node ed[MAXE * 2];
    if (scanf("%d %d", &V, &E) != 2 || V <= 0 || V > MAXV || E < 0 || E > MAXE) return 1;
    for (int i = 0; i < V; i++) head[i] = -1;
    for (int i = 0; i < E; i++) {
        int u, v; scanf("%d %d", &u, &v);
        ed[idx] = (Node){v, head[u]}; head[u] = idx++;
        ed[idx] = (Node){u, head[v]}; head[v] = idx++;
    }
    scanf("%d", &s);

    vis[s] = 1; q[rear++] = s;
    printf("BFS:");
    while (front < rear) {
        int u = q[front++];
        printf(" %d", u);
        for (int e = head[u]; e != -1; e = ed[e].next) {
            int v = ed[e].v;
            if (!vis[v]) { vis[v] = 1; q[rear++] = v; }
        }
    }
    printf("\n");
    return 0;
}
```
