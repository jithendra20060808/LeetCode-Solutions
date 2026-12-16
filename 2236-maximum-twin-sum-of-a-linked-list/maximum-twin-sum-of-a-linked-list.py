# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        if head is None or head.next is None:
            return head
        x = []
        l = []
        temp = head
        while temp is not None:
            x.append(temp.val)
            temp = temp.next
        i =0
        j = len(x)-1
        while i<=j:
            l.append(sum([x[i],x[j]]))
            i+=1
            j-=1
        return max(l)
        