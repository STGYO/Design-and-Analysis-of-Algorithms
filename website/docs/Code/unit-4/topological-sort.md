# Topological Sort

**Unit:** Unit 4 - Graph Algorithms

**Download C source:** [topological_sort.c](../../downloads/unit-4/topological_sort.c)

**Original location in repository:** `Unit4_Graph_Algorithms/topological_sort.c`

```c
/*
Topological Sort using Kahn's Algorithm (C99)
Time: O(V + E)
Space: O(V)
Input example: 6 6\n5 2\n5 0\n4 0\n4 1\n2 3\n3 1
Sample output: A topological order
*/
#include <stdio.h>

#define MAXV 200
#define MAXE 2000

typedef struct Node { int v, next; } Node;

int main(void) {
    int V, E;
    int head[MAXV], indeg[MAXV] = {0}, q[MAXV], front = 0, rear = 0, idx = 0;
    Node ed[MAXE];
    if (scanf("%d %d", &V, &E) != 2 || V <= 0 || V > MAXV || E < 0 || E > MAXE) return 1;
    for (int i = 0; i < V; i++) head[i] = -1;

    for (int i = 0; i < E; i++) {
        int u, v; scanf("%d %d", &u, &v);
        ed[idx] = (Node){v, head[u]}; head[u] = idx++;
        indeg[v]++;
    }

    for (int i = 0; i < V; i++) if (indeg[i] == 0) q[rear++] = i;
    printf("Topological order:");
    int cnt = 0;
    while (front < rear) {
        int u = q[front++];
        printf(" %d", u);
        cnt++;
        for (int e = head[u]; e != -1; e = ed[e].next) {
            int v = ed[e].v;
            if (--indeg[v] == 0) q[rear++] = v;
        }
    }
    if (cnt != V) printf(" (cycle detected)");
    printf("\n");
    return 0;
}
```
