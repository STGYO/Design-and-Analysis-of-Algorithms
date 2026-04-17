# Quick Sort

**Unit:** Unit 2 - Sorting, Searching and Divide-and-Conquer

**Download C source:** [quick_sort.c](../../downloads/unit-2/quick_sort.c)

**Original location in repository:** `Unit2_Sorting_Divide_Conquer/quick_sort.c`

```c
/*
Quick Sort (Lomuto partition, C99)
Time: Average O(n log n), Worst O(n^2)
Space: O(log n) recursion
Input example: 6\n10 7 8 9 1 5
Sample output: 1 5 7 8 9 10
*/
#include <stdio.h>

static int partition(int a[], int l, int r) {
    int pivot = a[r], i = l - 1;
    for (int j = l; j < r; j++) {
        if (a[j] <= pivot) {
            i++;
            int t = a[i]; a[i] = a[j]; a[j] = t;
        }
    }
    int t = a[i + 1]; a[i + 1] = a[r]; a[r] = t;
    return i + 1;
}

static void quick_sort(int a[], int l, int r) {
    if (l < r) {
        int p = partition(a, l, r);
        quick_sort(a, l, p - 1);
        quick_sort(a, p + 1, r);
    }
}

int main(void) {
    int n, a[1000];
    if (scanf("%d", &n) != 1 || n <= 0 || n > 1000) return 1;
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    quick_sort(a, 0, n - 1);
    for (int i = 0; i < n; i++) printf("%d%c", a[i], i + 1 == n ? '\n' : ' ');
    return 0;
}
```
