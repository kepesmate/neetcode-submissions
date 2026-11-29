# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxHeight(self, root: Optional[TreeNode]) -> int:
        if not root: return 0

        return 1 + max(self.maxHeight(root.left), self.maxHeight(root.right))
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root: return True

        if not self.isBalanced(root.left) or not self.isBalanced(root.right) or abs(self.maxHeight(root.left) - self.maxHeight(root.right)) > 1:
            return False

        return True