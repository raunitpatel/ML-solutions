# Binary Tree Traversal

Advanced | dsa

### The problem

A binary tree can be walked in three classic orders. Given the root of a tree, return the values in the requested order:

- `"preorder"`: node, then the left subtree, then the right subtree.
- `"inorder"`: the left subtree, then the node, then the right subtree.
- `"postorder"`: the left subtree, then the right subtree, then the node.

Implement `solve(root, order)`. The `TreeNode` class and the signature are already in the editor; do not change `TreeNode`.

### Examples

For the tree

```
    1
     \
      2
     /
    3
```

(`root = TreeNode(1, None, TreeNode(2, TreeNode(3)))`):

- `solve(root, "preorder")` returns `[1, 2, 3]`
- `solve(root, "inorder")` returns `[1, 3, 2]`
- `solve(root, "postorder")` returns `[3, 2, 1]`

For an empty tree, `solve(None, "inorder")` returns `[]`.

### Constraints

- The tree has 0 to 10 000 nodes; values are integers and may repeat.
- A tree can be one long chain of 10 000 nodes. Python stops plain recursion at about 1000 levels, so a recursive solution fails on such a chain. Use an explicit stack.
- `order` is always one of the three strings above.
- Run in O(n) time.

### Hints

<details>
<summary>Hint 1</summary>

Recursion is just a stack the language manages for you. Keep your own list of nodes still to visit and you can walk any depth.

</details>

<details>
<summary>Hint 2</summary>

Preorder: pop a node, record it, push its right child, then its left child (so left is popped first). Inorder: go left as far as possible pushing nodes, then pop, record, and move to the right child. Postorder: do a "node, right, left" walk and reverse the result.

</details>
