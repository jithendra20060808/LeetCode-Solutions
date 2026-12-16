# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if head is None or head.next is None:
            return head

        d = []
        temp = head

        while temp:
            d.append(temp)
            temp = temp.next

        n = len(d)
        k = k % n

        d = d[-k:] + d[:-k]

        dummy = ListNode()
        curr = dummy

        for i in d:
            curr.next = i
            curr = curr.next

        curr.next = None

        return dummy.next
