# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        if left == right:
            return head
        if not head:
            return head
        if not head.next:
            return head        
        slow = head
        dummy = ListNode(0)
        dummy.next = head
        prev = None
        for i in range(1,right+1):
            if left <= i <= right:
                nxt = slow.next
                slow.next = prev
                prev = slow
                slow = nxt
            else:
                slow = slow.next
        reorder = prev
        while reorder.next:
            reorder = reorder.next
        reorder.next = slow
        new = dummy
        for i in range(1,left):
            new = new.next
        new.next = prev
        return dummy.next

