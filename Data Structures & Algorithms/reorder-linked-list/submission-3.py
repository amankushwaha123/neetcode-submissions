# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head.next is None or head.next.next is None:
            return None
        else:
            lst = []
            curr = head
            while(curr):
                lst.append(curr)
                curr = curr.next
            l = 0
            r = len(lst)-1
            while(l<r):
                if len(lst) <= 2:
                    return None
                head.next = lst[r]
                l += 1
                if (l == r):
                    break
                lst[r].next = lst[l]
                r -= 1
                lst[r].next = None
                head = lst[l]


                
                
            
        
        
        