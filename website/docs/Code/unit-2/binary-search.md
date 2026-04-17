# Binary Search

**Unit:** Unit 2 - Sorting, Searching and Divide-and-Conquer

**Download C source:** [binary_search.c](../../downloads/unit-2/binary_search.c)

**Original location in repository:** `Unit2_Sorting_Divide_Conquer/binary_search.c`

```c
/*
Binary Search (iterative, C99)
Time: O(log n)
Space: O(1)
Input example: 6\n1 3 5 7 9 11\n7
Sample output: Found at index 3
*/
#include <stdio.h>

int main(void) {
    int n, key, a[1000];
    if (scanf("%d", &n) != 1 || n <= 0 || n > 1000) return 1;
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    scanf("%d", &key);

    int l = 0, r = n - 1;
    while (l <= r) {
        int m = l + (r - l) / 2;
        if (a[m] == key) {
            printf("Found at index %d\n", m);
            return 0;
        }
        if (a[m] < key) l = m + 1;
        else r = m - 1;
    }
    printf("Not found\n");
    return 0;
}
```
