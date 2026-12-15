class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        c = self.count(head)
        pos = c - n

        if pos == 0:
            return head.next

        i = 0
        prev = None
        temp = head

        while i < pos:
            prev = temp
            temp = temp.next
            i += 1

        prev.next = temp.next
        return head

    def count(self, head):
        c = 0
        temp = head

        while temp:
            c += 1
            temp = temp.next

        return c
        
        