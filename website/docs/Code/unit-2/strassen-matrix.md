# Strassen Matrix

**Unit:** Unit 2 - Sorting, Searching and Divide-and-Conquer

**Download C source:** [strassen_matrix.c](../../downloads/unit-2/strassen_matrix.c)

**Original location in repository:** `Unit2_Sorting_Divide_Conquer/strassen_matrix.c`

```c
/*
Strassen Matrix Multiplication (2x2 demo, C99)
Time: O(n^log2(7)) for general n
Space: O(n^2)
Input example: 1 2 3 4 5 6 7 8
Sample output: 19 22\n43 50
*/
#include <stdio.h>

int main(void) {
    int a, b, c, d, e, f, g, h;
    if (scanf("%d %d %d %d %d %d %d %d", &a, &b, &c, &d, &e, &f, &g, &h) != 8) return 1;

    int p1 = a * (f - h);
    int p2 = (a + b) * h;
    int p3 = (c + d) * e;
    int p4 = d * (g - e);
    int p5 = (a + d) * (e + h);
    int p6 = (b - d) * (g + h);
    int p7 = (a - c) * (e + f);

    int c11 = p5 + p4 - p2 + p6;
    int c12 = p1 + p2;
    int c21 = p3 + p4;
    int c22 = p1 + p5 - p3 - p7;

    printf("%d %d\n%d %d\n", c11, c12, c21, c22);
    return 0;
}
```
