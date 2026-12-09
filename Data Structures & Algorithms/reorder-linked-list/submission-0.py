# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        count = 0
        curr = head
        while curr:
            count+=1
            curr = curr.next

        mid = (count+1)//2

        midptr = head
        for _ in range(mid-1):
            midptr = midptr.next

        curr = midptr.next
        prev  = midptr.next = None

        while curr:
            nexts = curr.next
            curr.next = prev
            prev = curr
            curr = nexts
        
        midptr = prev

        curr = head
        nexts = curr.next
        for _ in range(mid):
            if midptr:
                nexts = curr.next
                curr.next = midptr
                tmp = midptr.next
                midptr.next = nexts
                midptr = tmp
                curr = nexts


        