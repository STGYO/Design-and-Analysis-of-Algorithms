# Kruskal MST

**Unit:** Unit 3 - Greedy and Dynamic Programming

**Download C source:** [kruskal_mst.c](../../downloads/unit-3/kruskal_mst.c)

**Original location in repository:** `Unit3_Greedy_Dynamic/kruskal_mst.c`

```c
/*
Kruskal MST (C99)
Time: O(E log E)
Space: O(V + E)
Input example: 4 5\n0 1 10\n0 2 6\n0 3 5\n1 3 15\n2 3 4
Sample output: MST weight: 19
*/
#include <stdio.h>

#define MAXE 2000
#define MAXV 500

typedef struct { int u, v, w; } Edge;

static int parent[MAXV], rnk[MAXV];

static void make_set(int n) { for (int i = 0; i < n; i++) { parent[i] = i; rnk[i] = 0; } }
static int find_set(int x) { return parent[x] == x ? x : (parent[x] = find_set(parent[x])); }
static void union_set(int a, int b) {
    a = find_set(a); b = find_set(b);
    if (a == b) return;
    if (rnk[a] < rnk[b]) parent[a] = b;
    else if (rnk[a] > rnk[b]) parent[b] = a;
    else { parent[b] = a; rnk[a]++; }
}

static void sort_edges(Edge e[], int m) {
    for (int i = 0; i < m - 1; i++)
        for (int j = 0; j < m - i - 1; j++)
            if (e[j].w > e[j + 1].w) { Edge t = e[j]; e[j] = e[j + 1]; e[j + 1] = t; }
}

int main(void) {
    int n, m;
    Edge e[MAXE];
    if (scanf("%d %d", &n, &m) != 2 || n <= 0 || n > MAXV || m < 0 || m > MAXE) return 1;
    for (int i = 0; i < m; i++) scanf("%d %d %d", &e[i].u, &e[i].v, &e[i].w);
    sort_edges(e, m);
    make_set(n);

    int total = 0, used = 0;
    for (int i = 0; i < m && used < n - 1; i++) {
        if (find_set(e[i].u) != find_set(e[i].v)) {
            union_set(e[i].u, e[i].v);
            total += e[i].w;
            used++;
        }
    }
    printf("MST weight: %d\n", total);
    return 0;
}
```
