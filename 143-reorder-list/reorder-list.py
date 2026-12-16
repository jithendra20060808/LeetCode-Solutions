# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        h = []
        l = []
        temp = head
        while temp is not None:
            h.append(temp)
            temp = temp.next
        i = 0
        j = len(h)-1
        if len(h)%2==0:
           while i <=j:
                l.append(h[i])
                l.append(h[j])
                i+=1
                j-=1
        else:
            while i <=j:
                l.append(h[i])
                l.append(h[j])
                i+=1
                j-=1
            l.pop()
        dummy = ListNode()
        curr = dummy
        for i in l:
            curr.next = i
            curr = curr.next
        curr.next = None
        return dummy.next