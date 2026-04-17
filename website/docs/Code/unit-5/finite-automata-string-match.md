# Finite Automata String Match

**Unit:** Unit 5 - String Matching and NP-Completeness

**Download C source:** [finite_automata_string_match.c](../../downloads/unit-5/finite_automata_string_match.c)

**Original location in repository:** `Unit5_String_NP/finite_automata_string_match.c`

```c
/*
Finite Automata String Matching (C99)
Time: O(m * ALPHABET + n)
Space: O(m * ALPHABET)
Input example: AABAACAADAABAABA AABA
Sample output: Pattern found at index 0, 9, 12
*/
#include <stdio.h>
#include <string.h>

#define ALPHABET 256

static int get_next_state(const char *pat, int m, int state, int x) {
    if (state < m && x == (unsigned char)pat[state]) return state + 1;
    for (int ns = state; ns > 0; ns--) {
        if ((unsigned char)pat[ns - 1] == x) {
            int i = 0;
            while (i < ns - 1 && pat[i] == pat[state - ns + 1 + i]) i++;
            if (i == ns - 1) return ns;
        }
    }
    return 0;
}

int main(void) {
    char txt[5001], pat[1001];
    static int TF[1001][ALPHABET];
    if (scanf("%5000s %1000s", txt, pat) != 2) return 1;

    int n = (int)strlen(txt), m = (int)strlen(pat);
    for (int s = 0; s <= m; s++)
        for (int x = 0; x < ALPHABET; x++)
            TF[s][x] = get_next_state(pat, m, s, x);

    int state = 0;
    for (int i = 0; i < n; i++) {
        state = TF[state][(unsigned char)txt[i]];
        if (state == m) printf("Pattern found at index %d\n", i - m + 1);
    }
    return 0;
}
```
