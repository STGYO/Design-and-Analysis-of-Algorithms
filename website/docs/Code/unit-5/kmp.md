# KMP

**Unit:** Unit 5 - String Matching and NP-Completeness

**Download C source:** [kmp.c](../../downloads/unit-5/kmp.c)

**Original location in repository:** `Unit5_String_NP/kmp.c`

```c
/*
Knuth-Morris-Pratt String Matching (C99)
Time: O(n + m)
Space: O(m)
Input example: ABABDABACDABABCABAB ABABCABAB
Sample output: Pattern found at index 10
*/
#include <stdio.h>
#include <string.h>

static void build_lps(const char *p, int m, int lps[]) {
    int len = 0;
    lps[0] = 0;
    for (int i = 1; i < m; ) {
        if (p[i] == p[len]) lps[i++] = ++len;
        else if (len) len = lps[len - 1];
        else lps[i++] = 0;
    }
}

int main(void) {
    char txt[5001], pat[1001];
    int lps[1001];
    if (scanf("%5000s %1000s", txt, pat) != 2) return 1;
    int n = (int)strlen(txt), m = (int)strlen(pat);
    build_lps(pat, m, lps);

    int i = 0, j = 0;
    while (i < n) {
        if (txt[i] == pat[j]) { i++; j++; }
        if (j == m) { printf("Pattern found at index %d\n", i - j); j = lps[j - 1]; }
        else if (i < n && txt[i] != pat[j]) {
            if (j) j = lps[j - 1];
            else i++;
        }
    }
    return 0;
}
```
