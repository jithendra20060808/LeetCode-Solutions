class Solution:
    def oddEvenList(self, head):
        if not head or not head.next:
            return head

        list1 = ListNode()
        list2 = ListNode()

        curr1 = list1
        curr2 = list2

        temp = head
        pos = 1

        while temp:
            if pos % 2 == 1:
                curr1.next = temp
                curr1 = curr1.next
            else:
                curr2.next = temp
                curr2 = curr2.next

            temp = temp.next
            pos += 1

        curr1.next = None
        curr2.next = None

        curr1.next = list2.next

        return list1.next