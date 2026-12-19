# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        a1 = []
        a2 = []
        b1 = []
        b2 = []
        temp1 = l1
        while temp1 is not None:
            a1.append(temp1.val)
            temp1 = temp1.next
        temp2 = l2
        while temp2 is not None:
            a2.append(temp2.val)
            temp2 = temp2.next
        for i in a1:
            b1.append(str(i))
        b1[:] = b1[::-1]
        for j in a2:
            b2.append(str(j))
        b2[:] = b2[::-1]
        c1 = ""
        c2 = ""
        for k in b1:
            c1+=k
        for l in b2:
            c2+=l
        m = int(c1)+int(c2)
        x = str(m)[::-1]
        d =[]
        for i in x:
            d.append(int(i))
        dummy = ListNode()
        curr = dummy
        for i in d:
            curr.next = ListNode(i)
            curr = curr.next
        return dummy.next

        

        