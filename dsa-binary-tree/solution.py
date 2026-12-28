class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right



def solve(root: "TreeNode", order: str) -> list[int]:
    """
    root: the root TreeNode of a binary tree, or None for an empty tree
    order: "preorder", "inorder" or "postorder"

    Returns:
        The node values in that traversal order. The tree can be a chain
        of 10 000 nodes, so do not rely on plain recursion.
    """
    result = []
    stack = [(root, False)]

    while stack:
        node, ready_to_visit = stack.pop()

        if node is None:
            continue

        if ready_to_visit:
            result.append(node.val)
            continue

        left = (node.left, False)
        right = (node.right, False)
        visit = (node, True)

        if order == "preorder":
            stack.extend([right, left, visit])
        elif order == "inorder":
            stack.extend([right, visit, left])
        else:  # postorder
            stack.extend([visit, right, left])

    return result
