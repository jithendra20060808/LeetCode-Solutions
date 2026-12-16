# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        temp = head
        l = []
        while temp is not None:
            l.append(temp.val)
            temp = temp.next
        l[:] = l[::-1]
        dummy = ListNode()
        curr = dummy
        for i in l:
            curr.next = ListNode(i)
            curr = curr.next
        head = dummy.next
        return head