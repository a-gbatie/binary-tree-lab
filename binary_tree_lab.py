from typing import Optional


class TreeNode:
  def __init__(self, val: int):
    self.val = val
    self.left: Optional["TreeNode"] = None
    self.right: Optional["TreeNode"] = None


def max_depth(root: Optional[TreeNode]) -> int:
  # Base case: an emtpy tree with a depth of 0
  if root is None:
    return 0

  # Recursively calculate both subtree depths
  left_depth = max_depth(root.left)
  right_depth = max_depth(root.right)

  # Return the current node in the maximum depth
  return 1 + max(left_depth, right_depth)


def lowest_common_ancestor(
  root: Optional[TreeNode], p: TreeNode, q: TreeNode
) -> Optional[TreeNode]:
  if root is None:
    return None

  # Both target nodes are in the left subtree
  if p.val < root.val and q.val < root.val:
    return lowest_common_ancestor(root.left, p, q)

  # Both target node are in the right subtree
  if p.val > root.val and q.val > root.val:
    return lowest_common_ancestor(root.right, p, q)

  # The paths diverge, or the current node is a target
  return root
