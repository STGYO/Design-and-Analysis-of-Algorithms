# Binary Search Tree

**Unit:** Unit 2 - Sorting, Searching and Divide-and-Conquer

**Download C source:** [binary_search_tree.c](../../downloads/unit-2/binary_search_tree.c)

**Original location in repository:** `Unit2_Sorting_Divide_Conquer/binary_search_tree.c`

```c
/*
Binary Search Tree Operations (C99)
Time: O(h) per insert/search
Space: O(n)
Input example: 7\n50 30 20 40 70 60 80\n60
Sample output: Inorder: 20 30 40 50 60 70 80\nFound
*/
#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int key;
    struct Node *left, *right;
} Node;

static Node* new_node(int key) {
    Node *n = (Node*)malloc(sizeof(Node));
    n->key = key; n->left = n->right = NULL;
    return n;
}

static Node* insert(Node *root, int key) {
    if (!root) return new_node(key);
    if (key < root->key) root->left = insert(root->left, key);
    else if (key > root->key) root->right = insert(root->right, key);
    return root;
}

static int search(Node *root, int key) {
    if (!root) return 0;
    if (root->key == key) return 1;
    if (key < root->key) return search(root->left, key);
    return search(root->right, key);
}

static void inorder(Node *root) {
    if (!root) return;
    inorder(root->left);
    printf("%d ", root->key);
    inorder(root->right);
}

int main(void) {
    int n, x, key;
    if (scanf("%d", &n) != 1 || n <= 0 || n > 1000) return 1;
    Node *root = NULL;
    for (int i = 0; i < n; i++) { scanf("%d", &x); root = insert(root, x); }
    scanf("%d", &key);
    printf("Inorder: "); inorder(root); printf("\n");
    printf(search(root, key) ? "Found\n" : "Not found\n");
    return 0;
}
```
