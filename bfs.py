# UC5 – Apply BFS on tree structure (level order traversal)

from typing import Optional, List
from collections import deque


class TreeNode:
    """Binary Tree Node."""

    def __init__(self, value: int) -> None:
        self.value = value
        self.left: Optional["TreeNode"] = None
        self.right: Optional["TreeNode"] = None


class BinaryTree:
    """Binary Tree with BFS traversal."""

    @staticmethod
    def level_order(root: Optional[TreeNode]) -> List[int]:
        """
        Perform BFS (level-order traversal) on tree.

        :param root: Root node of tree
        :return: List of values in level order
        """
        if not root:
            return []

        queue = deque([root])
        traversal: List[int] = []

        while queue:
            node = queue.popleft()
            traversal.append(node.value)

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        return traversal


def main() -> None:
    """Main execution function."""
    # Create tree
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)
    root.left.right = TreeNode(5)

    print("Level Order Traversal:", BinaryTree.level_order(root))


if __name__ == "__main__":
    main()