# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:

        if head is None or head.next is None:
            return head

        d = []
        temp = head

        while temp is not None:
            d.append(temp)
            temp = temp.next

        for i in range(0, len(d)-1, 2):
            d[i], d[i+1] = d[i+1], d[i]

        dummy = ListNode()
        curr = dummy

        for i in d:
            curr.next = i
            curr = curr.next

        curr.next = None

        return dummy.next
        
        