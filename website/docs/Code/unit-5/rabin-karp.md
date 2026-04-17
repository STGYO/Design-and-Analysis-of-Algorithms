# Rabin Karp

**Unit:** Unit 5 - String Matching and NP-Completeness

**Download C source:** [rabin_karp.c](../../downloads/unit-5/rabin_karp.c)

**Original location in repository:** `Unit5_String_NP/rabin_karp.c`

```c
/*
Rabin-Karp String Matching (C99)
Time: Average O(n+m), Worst O(nm)
Space: O(1)
Input example: GEEKSFORGEEKS GEEK
Sample output: Pattern found at index 0 and 8
*/
#include <stdio.h>
#include <string.h>

#define D 256
#define Q 101

int main(void) {
    char txt[5001], pat[1001];
    if (scanf("%5000s %1000s", txt, pat) != 2) return 1;

    int n = (int)strlen(txt), m = (int)strlen(pat);
    if (m > n) return 0;
    int h = 1, p = 0, t = 0;

    for (int i = 0; i < m - 1; i++) h = (h * D) % Q;
    for (int i = 0; i < m; i++) {
        p = (D * p + pat[i]) % Q;
        t = (D * t + txt[i]) % Q;
    }

    for (int i = 0; i <= n - m; i++) {
        if (p == t) {
            int j = 0;
            while (j < m && txt[i + j] == pat[j]) j++;
            if (j == m) printf("Pattern found at index %d\n", i);
        }
        if (i < n - m) {
            t = (D * (t - txt[i] * h) + txt[i + m]) % Q;
            if (t < 0) t += Q;
        }
    }
    return 0;
}
```
