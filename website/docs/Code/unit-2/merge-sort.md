# Merge Sort

**Unit:** Unit 2 - Sorting, Searching and Divide-and-Conquer

**Download C source:** [merge_sort.c](../../downloads/unit-2/merge_sort.c)

**Original location in repository:** `Unit2_Sorting_Divide_Conquer/merge_sort.c`

```c
/*
Merge Sort (C99)
Time: O(n log n)
Space: O(n)
Input example: 6\n38 27 43 3 9 82
Sample output: 3 9 27 38 43 82
*/
#include <stdio.h>

static void merge(int a[], int l, int m, int r) {
    int n1 = m - l + 1, n2 = r - m;
    int L[1000], R[1000];
    for (int i = 0; i < n1; i++) L[i] = a[l + i];
    for (int j = 0; j < n2; j++) R[j] = a[m + 1 + j];
    int i = 0, j = 0, k = l;
    while (i < n1 && j < n2) a[k++] = (L[i] <= R[j]) ? L[i++] : R[j++];
    while (i < n1) a[k++] = L[i++];
    while (j < n2) a[k++] = R[j++];
}

static void merge_sort(int a[], int l, int r) {
    if (l >= r) return;
    int m = l + (r - l) / 2;
    merge_sort(a, l, m);
    merge_sort(a, m + 1, r);
    merge(a, l, m, r);
}

int main(void) {
    int n, a[1000];
    if (scanf("%d", &n) != 1 || n <= 0 || n > 1000) return 1;
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    merge_sort(a, 0, n - 1);
    for (int i = 0; i < n; i++) printf("%d%c", a[i], i + 1 == n ? '\n' : ' ');
    return 0;
}
```
