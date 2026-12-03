# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head
        odd = head
        dummy = ListNode(0)
        dummy.next = head
        even = dummy
        while odd.next and odd.next.next:
            even.next = odd.next
            odd.next = odd.next.next
            odd = odd.next
            even = even.next
        o_nxt = odd.next
        odd.next = None
        even.next = o_nxt
        odd.next = dummy.next
        return head
            
