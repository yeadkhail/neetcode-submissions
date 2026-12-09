# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        maxval = 0
        
        def finder(node):
            nonlocal maxval
            if not node:
                return 0
            
            left = finder(node.left)
            right = finder(node.right)

            maxval = max(maxval, left+right)

            return max(left,right)+1
        
        finder(root)
        return maxval 
        