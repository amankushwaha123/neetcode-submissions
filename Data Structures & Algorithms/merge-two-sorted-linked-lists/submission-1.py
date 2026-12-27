# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None and list2 is not None:
            return list2
        elif list1 is not None and list2 is None:
            return list1
        elif list1 is None and list2 is None:
            return None
        else:
            dummy = curr = ListNode()
            l1 = list1
            l2 = list2
            # if l1.val <= l2.val:
            #     curr = l1
            #     curr = l1.next
            # else:
            #     curr = l2
            #     curr = l2.next
            while l1 and l2:
                if(l1.val <= l2.val):
                    curr.next = l1
                    l1 = l1.next
                else:
                    curr.next = l2
                    l2=l2.next
                curr = curr.next
            curr.next = l1 or l2
            return dummy.next
        