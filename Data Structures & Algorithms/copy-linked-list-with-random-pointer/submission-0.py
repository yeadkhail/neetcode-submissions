"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        if not head:
            return None
        old_to_new = {}

        left = head

        while left:
            old_to_new[left] = Node(left.val)
            left = left.next
        
        left = head

        while left:
            old_to_new[left].next = old_to_new.get(left.next)
            old_to_new[left].random = old_to_new.get(left.random)
            left = left.next

        return old_to_new[head]