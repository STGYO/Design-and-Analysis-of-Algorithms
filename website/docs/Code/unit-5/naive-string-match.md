# Naive String Match

**Unit:** Unit 5 - String Matching and NP-Completeness

**Download C source:** [naive_string_match.c](../../downloads/unit-5/naive_string_match.c)

**Original location in repository:** `Unit5_String_NP/naive_string_match.c`

```c
/*
Naive String Matching (C99)
Time: O((n-m+1)*m)
Space: O(1)
Input example: AABAACAADAABAABA AABA
Sample output: Pattern found at index 0, 9, 12
*/
#include <stdio.h>
#include <string.h>

int main(void) {
    char text[5001], pat[1001];
    if (scanf("%5000s %1000s", text, pat) != 2) return 1;
    int n = (int)strlen(text), m = (int)strlen(pat);
    for (int i = 0; i <= n - m; i++) {
        int j = 0;
        while (j < m && text[i + j] == pat[j]) j++;
        if (j == m) printf("Pattern found at index %d\n", i);
    }
    return 0;
}
```
