# Graph Adj List

**Unit:** Unit 4 - Graph Algorithms

**Download C source:** [graph_adj_list.c](../../downloads/unit-4/graph_adj_list.c)

**Original location in repository:** `Unit4_Graph_Algorithms/graph_adj_list.c`

```c
/*
Graph Representation using Adjacency List (C99)
Time to build: O(V + E)
Space: O(V + E)
Input example: 4 4\n0 1\n0 2\n1 2\n2 3
Sample output: adjacency list by vertex
*/
#include <stdio.h>

#define MAXV 100
#define MAXE 1000

typedef struct Node { int v, next; } Node;

int main(void) {
    int V, E;
    int head[MAXV], idx = 0;
    Node edges[MAXE * 2];
    if (scanf("%d %d", &V, &E) != 2 || V <= 0 || V > MAXV || E < 0 || E > MAXE) return 1;
    for (int i = 0; i < V; i++) head[i] = -1;

    for (int i = 0; i < E; i++) {
        int u, v; scanf("%d %d", &u, &v);
        edges[idx] = (Node){v, head[u]}; head[u] = idx++;
        edges[idx] = (Node){u, head[v]}; head[v] = idx++;
    }

    for (int u = 0; u < V; u++) {
        printf("%d:", u);
        for (int e = head[u]; e != -1; e = edges[e].next) printf(" %d", edges[e].v);
        printf("\n");
    }
    return 0;
}
```
