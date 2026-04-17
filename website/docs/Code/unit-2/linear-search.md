# Linear Search

**Unit:** Unit 2 - Sorting, Searching and Divide-and-Conquer

**Download C source:** [linear_search.c](../../downloads/unit-2/linear_search.c)

**Original location in repository:** `Unit2_Sorting_Divide_Conquer/linear_search.c`

```c
/*
Linear Search (C99)
Time: O(n)
Space: O(1)
Input example: 5\n10 20 30 40 50\n30
Sample output: Found at index 2
*/
#include <stdio.h>

int main(void) {
    int n, key;
    int a[1000];
    if (scanf("%d", &n) != 1 || n <= 0 || n > 1000) return 1;
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    scanf("%d", &key);
    for (int i = 0; i < n; i++) {
        if (a[i] == key) {
            printf("Found at index %d\n", i);
            return 0;
        }
    }
    printf("Not found\n");
    return 0;
}
```
