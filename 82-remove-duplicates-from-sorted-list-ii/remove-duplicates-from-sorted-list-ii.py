class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        d = {}
        l = []

        temp = head

        while temp is not None:
            d[temp.val] = d.get(temp.val, 0) + 1
            temp = temp.next

        for key, val in d.items():
            if val == 1:
                l.append(key)

        dummy = ListNode()
        curr = dummy

        for i in l:
            curr.next = ListNode(i)
            curr = curr.next

        head = dummy.next
        return head