# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        h = []
        temp = head
        while temp is not None:
            h.append(temp.val)
            temp = temp.next
        l = []
        for i in h:
            if i<x:
                l.append(i)
        for j in h:
            if j>=x:
                l.append(j)
        dummy = ListNode()
        curr = dummy
        for i in l:
            curr.next = ListNode(i)
            curr = curr.next
        head = dummy.next
        return head

        