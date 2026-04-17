/*
Graph Representation using Adjacency Matrix (C99)
Time to build: O(V^2) for input matrix
Space: O(V^2)
Input example: 3 then 3x3 matrix
Sample output: printed matrix
*/
#include <stdio.h>

int main(void) {
    int n, g[100][100];
    if (scanf("%d", &n) != 1 || n <= 0 || n > 100) return 1;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) scanf("%d", &g[i][j]);

    printf("Adjacency Matrix:\n");
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) printf("%d%c", g[i][j], j + 1 == n ? '\n' : ' ');
    }
    return 0;
}