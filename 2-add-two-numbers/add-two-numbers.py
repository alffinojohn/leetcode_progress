# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        carryOn = 0
        head = ListNode(0)
        dummy = head

        while l1 or l2 or carryOn:
            if l1:
                val1 = l1.val
                l1 = l1.next
            else: 
                val1 = 0

            if l2:
                val2 = l2.val
                l2 = l2.next
            else:
                val2 = 0

            total = val1 + val2 + carryOn
            acc = total % 10
            carryOn = total // 10

            dummy.next = ListNode(acc)
            dummy = dummy.next

        return head.next




