# Matrix Multiplication

**Unit:** Unit 2 - Sorting, Searching and Divide-and-Conquer

**Download C source:** [matrix_multiplication.c](../../downloads/unit-2/matrix_multiplication.c)

**Original location in repository:** `Unit2_Sorting_Divide_Conquer/matrix_multiplication.c`

```c
/*
Classical Matrix Multiplication (C99)
Time: O(n^3)
Space: O(n^2)
Input example: n=2
A = [1 2; 3 4], B = [5 6; 7 8]
Sample output: [19 22; 43 50]
*/
#include <stdio.h>

int main(void) {
    int n;
    if (scanf("%d", &n) != 1 || n <= 0 || n > 20) return 1;
    int A[20][20], B[20][20], C[20][20] = {{0}};
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) scanf("%d", &A[i][j]);
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) scanf("%d", &B[i][j]);
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            for (int k = 0; k < n; k++)
                C[i][j] += A[i][k] * B[k][j];

    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) printf("%d%c", C[i][j], j + 1 == n ? '\n' : ' ');
    }
    return 0;
}
```
