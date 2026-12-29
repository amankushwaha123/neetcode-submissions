# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        prev = head
        curr = prev.next
        while(curr and curr.next):
            temp = head
            while(temp.next.next):
                temp = temp.next
            prev.next = temp.next
            temp.next = None
            prev = prev.next
            prev.next  = curr
            prev = curr
            curr = curr.next
        # while (head):
        #     print (head.val)
        #     head = head.next
        return None
        


        
        
        


        