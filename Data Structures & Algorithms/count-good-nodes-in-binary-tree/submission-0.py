# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0

        def traverser(node,prevval):
            if not node:
                return 
            nonlocal count
            if node.val >= prevval:
                count += 1
                prevval = node.val
            traverser(node.left,prevval)
            traverser(node.right,prevval)
        
        traverser(root, -100)
        return count
