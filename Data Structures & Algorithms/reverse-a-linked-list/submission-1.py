# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# Recursion
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        p = self.rev(head,None)
        return p
    
    def rev(self,curr,prev):
        if not curr:
            return prev
        nxt = curr.next
        curr.next = prev
        return self.rev(nxt,curr) 
        