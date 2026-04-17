CC=gcc
CFLAGS=-std=c99 -Wall -Wextra -O2

UNIT2_SRCS=$(wildcard Unit2_Sorting_Divide_Conquer/*.c)
UNIT3_SRCS=$(wildcard Unit3_Greedy_Dynamic/*.c)
UNIT4_SRCS=$(wildcard Unit4_Graph_Algorithms/*.c)
UNIT5_SRCS=$(wildcard Unit5_String_NP/*.c)
SRCS=$(UNIT2_SRCS) $(UNIT3_SRCS) $(UNIT4_SRCS) $(UNIT5_SRCS)
BINS=$(SRCS:.c=.exe)

all: $(BINS)

%.exe: %.c
$(CC) $(CFLAGS) $< -o $@

clean:
-del /Q Unit2_Sorting_Divide_Conquer\*.exe 2>NUL
-del /Q Unit3_Greedy_Dynamic\*.exe 2>NUL
-del /Q Unit4_Graph_Algorithms\*.exe 2>NUL
-del /Q Unit5_String_NP\*.exe 2>NUL

.PHONY: all clean