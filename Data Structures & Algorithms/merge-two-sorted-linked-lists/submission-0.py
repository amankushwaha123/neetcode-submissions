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
            l1 = []
            curr1 = list1
            curr2 = list2

            while curr1:
                l1.append(curr1.val)
                curr1 = curr1.next

            while curr2:
                l1.append(curr2.val)
                curr2 = curr2.next
            l1.sort()
            # converting list into linkedlist
            head = ListNode(l1[0])
            curr = head
            for i in l1[1:]:
                curr.next = ListNode(i)
                curr = curr.next
            return head

     
        