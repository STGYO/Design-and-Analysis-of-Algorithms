# Selection Sort

**Unit:** Unit 2 - Sorting, Searching and Divide-and-Conquer

**Download C source:** [selection_sort.c](../../downloads/unit-2/selection_sort.c)

**Original location in repository:** `Unit2_Sorting_Divide_Conquer/selection_sort.c`

```c
/*
Selection Sort (C99)
Time: O(n^2)
Space: O(1)
Input example: 5\n64 25 12 22 11
Sample output: 11 12 22 25 64
*/
#include <stdio.h>

static void selection_sort(int a[], int n) {
    for (int i = 0; i < n - 1; i++) {
        int min_idx = i;
        for (int j = i + 1; j < n; j++) {
            if (a[j] < a[min_idx]) min_idx = j;
        }
        int t = a[i]; a[i] = a[min_idx]; a[min_idx] = t;
    }
}

int main(void) {
    int n;
    if (scanf("%d", &n) != 1 || n <= 0 || n > 1000) return 1;
    int a[1000];
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    selection_sort(a, n);
    for (int i = 0; i < n; i++) printf("%d%c", a[i], i + 1 == n ? '\n' : ' ');
    return 0;
}
```
