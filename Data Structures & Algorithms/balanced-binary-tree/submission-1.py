# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        isbalanced = True
        def checker(node):
            nonlocal isbalanced
            if not node:
                return 0
            left = checker(node.left)
            right = checker(node.right)
            if abs(left-right) > 1:
                isbalanced = False

            return max(left,right) + 1
        
        checker(root)
        return isbalanced
        