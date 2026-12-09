# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        self.isSame = True
        def checker(a,b):
            if not a and not b:
                return True
            if not a or not b:
                self.isSame = False
                return False
            if a.val != b.val:
                self.isSame = False
            else:
                checker(a.left,b.left)
                checker(a.right,b.right)
            return True

        checker(p,q)
        return self.isSame
        