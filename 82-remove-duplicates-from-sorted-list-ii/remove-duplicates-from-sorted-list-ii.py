# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        if not head or not head.next:
            return head
        slow = head
        fast = head.next
        dummy = ListNode(0)
        out = dummy
        while slow and fast:
            if slow.val == fast.val:
                while fast and slow.val == fast.val:
                    fast = fast.next
                slow = fast
                fast = fast.next if fast else None
            elif slow.val != fast.val:
                nxt = slow.next
                slow.next = None
                out.next = slow
                slow = nxt
                fast = fast.next
                out = out.next
        if slow:
            out.next = slow
        return dummy.next
            