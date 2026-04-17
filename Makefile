CC=gcc
CFLAGS=-std=c99 -Wall -Wextra -O2
PYTHON=python
WEBSITE_DIR=website
WEBSITE_REQUIREMENTS=$(WEBSITE_DIR)/requirements.txt
WEBSITE_GENERATOR=$(WEBSITE_DIR)/scripts/generate_docs.py
WEBSITE_MKDOCS_CONFIG=$(WEBSITE_DIR)/mkdocs.yml

UNIT2_SRCS=$(wildcard Unit2_Sorting_Divide_Conquer/*.c)
UNIT3_SRCS=$(wildcard Unit3_Greedy_Dynamic/*.c)
UNIT4_SRCS=$(wildcard Unit4_Graph_Algorithms/*.c)
UNIT5_SRCS=$(wildcard Unit5_String_NP/*.c)
SRCS=$(UNIT2_SRCS) $(UNIT3_SRCS) $(UNIT4_SRCS) $(UNIT5_SRCS)
BINS=$(SRCS:.c=.exe)

all: $(BINS)

%.exe: %.c
	$(CC) $(CFLAGS) $< -o $@

website-install:
	$(PYTHON) -m pip install -r $(WEBSITE_REQUIREMENTS)

website-generate:
	$(PYTHON) $(WEBSITE_GENERATOR)

website-build: website-generate
	$(PYTHON) -m mkdocs build --clean -f $(WEBSITE_MKDOCS_CONFIG)

website-serve: website-generate
	$(PYTHON) -m mkdocs serve -f $(WEBSITE_MKDOCS_CONFIG)

website-deploy: website-generate
	$(PYTHON) -m mkdocs gh-deploy --force -f $(WEBSITE_MKDOCS_CONFIG)

website-clean:
	-if exist website\site rmdir /S /Q website\site
	-if exist website\docs rmdir /S /Q website\docs
	-if exist website\mkdocs.yml del /Q website\mkdocs.yml

clean:
	-del /Q Unit2_Sorting_Divide_Conquer\*.exe 2>NUL
	-del /Q Unit3_Greedy_Dynamic\*.exe 2>NUL
	-del /Q Unit4_Graph_Algorithms\*.exe 2>NUL
	-del /Q Unit5_String_NP\*.exe 2>NUL

.PHONY: all clean website-install website-generate website-build website-serve website-deploy website-clean