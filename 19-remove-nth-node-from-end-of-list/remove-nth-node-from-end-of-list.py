# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        slow = head
        counter = 1
        if head is None:
            return head
        while slow.next:
            slow = slow.next
            counter+=1
        if counter == n:
            return head.next
        n = counter - n
        slow = head
        for i in range(n-1):
            slow = slow.next
        slow.next = slow.next.next
        return head
