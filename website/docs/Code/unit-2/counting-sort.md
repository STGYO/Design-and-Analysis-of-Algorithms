# Counting Sort

**Unit:** Unit 2 - Sorting, Searching and Divide-and-Conquer

**Download C source:** [counting_sort.c](../../downloads/unit-2/counting_sort.c)

**Original location in repository:** `Unit2_Sorting_Divide_Conquer/counting_sort.c`

```c
/*
Counting Sort for non-negative integers (C99)
Time: O(n + k)
Space: O(n + k)
Input example: 7\n4 2 2 8 3 3 1
Sample output: 1 2 2 3 3 4 8
*/
#include <stdio.h>
#include <stdlib.h>

static void counting_sort(int a[], int n) {
    int maxv = a[0];
    for (int i = 1; i < n; i++) if (a[i] > maxv) maxv = a[i];
    int *count = (int *)calloc((size_t)maxv + 1, sizeof(int));
    int *out = (int *)malloc((size_t)n * sizeof(int));
    for (int i = 0; i < n; i++) count[a[i]]++;
    for (int i = 1; i <= maxv; i++) count[i] += count[i - 1];
    for (int i = n - 1; i >= 0; i--) out[--count[a[i]]] = a[i];
    for (int i = 0; i < n; i++) a[i] = out[i];
    free(count); free(out);
}

int main(void) {
    int n, a[1000];
    if (scanf("%d", &n) != 1 || n <= 0 || n > 1000) return 1;
    for (int i = 0; i < n; i++) {
        scanf("%d", &a[i]);
        if (a[i] < 0) return 1;
    }
    counting_sort(a, n);
    for (int i = 0; i < n; i++) printf("%d%c", a[i], i + 1 == n ? '\n' : ' ');
    return 0;
}
```
