# Bubble Sort

**Unit:** Unit 2 - Sorting, Searching and Divide-and-Conquer

**Download C source:** [bubble_sort.c](../../downloads/unit-2/bubble_sort.c)

**Original location in repository:** `Unit2_Sorting_Divide_Conquer/bubble_sort.c`

```c
/*
Bubble Sort (C99)
Time: O(n^2), best O(n)
Space: O(1)
Input example: 5\n5 1 4 2 8
Sample output: 1 2 4 5 8
*/
#include <stdio.h>

static void bubble_sort(int a[], int n) {
    for (int i = 0; i < n - 1; i++) {
        int swapped = 0;
        for (int j = 0; j < n - i - 1; j++) {
            if (a[j] > a[j + 1]) {
                int t = a[j]; a[j] = a[j + 1]; a[j + 1] = t;
                swapped = 1;
            }
        }
        if (!swapped) break;
    }
}

int main(void) {
    int n, a[1000];
    if (scanf("%d", &n) != 1 || n <= 0 || n > 1000) return 1;
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    bubble_sort(a, n);
    for (int i = 0; i < n; i++) printf("%d%c", a[i], i + 1 == n ? '\n' : ' ');
    return 0;
}
```
