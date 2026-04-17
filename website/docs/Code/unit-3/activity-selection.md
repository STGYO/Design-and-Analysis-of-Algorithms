# Activity Selection

**Unit:** Unit 3 - Greedy and Dynamic Programming

**Download C source:** [activity_selection.c](../../downloads/unit-3/activity_selection.c)

**Original location in repository:** `Unit3_Greedy_Dynamic/activity_selection.c`

```c
/*
Activity Selection (Greedy, C99)
Time: O(n log n) due to sorting
Space: O(1) extra (excluding input)
Input example: 6\n1 3 0 5 8 5\n2 4 6 7 9 9
Sample output: Selected activities count: 4
*/
#include <stdio.h>

typedef struct { int s, f; } Activity;

static void sort_by_finish(Activity a[], int n) {
    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - i - 1; j++) {
            if (a[j].f > a[j + 1].f) {
                Activity t = a[j]; a[j] = a[j + 1]; a[j + 1] = t;
            }
        }
    }
}

int main(void) {
    int n;
    Activity a[200];
    if (scanf("%d", &n) != 1 || n <= 0 || n > 200) return 1;
    for (int i = 0; i < n; i++) scanf("%d", &a[i].s);
    for (int i = 0; i < n; i++) scanf("%d", &a[i].f);
    sort_by_finish(a, n);

    int count = 1, last = 0;
    for (int i = 1; i < n; i++) {
        if (a[i].s >= a[last].f) { count++; last = i; }
    }
    printf("Selected activities count: %d\n", count);
    return 0;
}
```
