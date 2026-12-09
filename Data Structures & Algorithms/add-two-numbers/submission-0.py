# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        curr1 = l1
        curr2 = l2

        dummy = ListNode()
        new = dummy

        if not l1 and not l2:
            return None
        carry = 0
        while curr1 or curr2:
            if curr1 and curr2:
                new.next = ListNode((curr1.val+ curr2.val + carry)%10)
                new = new.next
                carry = (curr1.val+ curr2.val + carry)//10
                curr1 = curr1.next
                curr2 = curr2.next
            elif curr1:
                new.next = new.next = ListNode((curr1.val + carry)%10)
                new = new.next
                carry = (curr1.val+ carry)//10
                curr1 = curr1.next
            else:
                new.next =  ListNode((curr2.val + carry)%10)
                new = new.next
                carry = (curr2.val+ carry)//10
                curr2 = curr2.next
        
        if carry > 0:
            new.next = ListNode(carry)


        return dummy.next
        