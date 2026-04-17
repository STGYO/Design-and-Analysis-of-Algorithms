# Insertion Sort

**Unit:** Unit 2 - Sorting, Searching and Divide-and-Conquer

**Download C source:** [insertion_sort.c](../../downloads/unit-2/insertion_sort.c)

**Original location in repository:** `Unit2_Sorting_Divide_Conquer/insertion_sort.c`

```c
/*
Insertion Sort (C99)
Time: O(n^2), best O(n)
Space: O(1)
Input example: 6\n5 2 4 6 1 3
Sample output: 1 2 3 4 5 6
*/
#include <stdio.h>

static void insertion_sort(int a[], int n) {
    for (int i = 1; i < n; i++) {
        int key = a[i], j = i - 1;
        while (j >= 0 && a[j] > key) {
            a[j + 1] = a[j];
            j--;
        }
        a[j + 1] = key;
    }
}

int main(void) {
    int n, a[1000];
    if (scanf("%d", &n) != 1 || n <= 0 || n > 1000) return 1;
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    insertion_sort(a, n);
    for (int i = 0; i < n; i++) printf("%d%c", a[i], i + 1 == n ? '\n' : ' ');
    return 0;
}
```
