# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head or not head.next:
            return head
        counter = 1
        dummy = head
        while dummy.next:
            dummy = dummy.next
            counter+=1
        k = k%counter
        if  k == counter or k==0:
            return head
        slow = head
        prev = None
        while slow:
            nxt = slow.next
            slow.next = prev
            prev = slow
            slow = nxt
        new_head = new_tail = prev
        for i in range (k):
            if i == k-1:
                nxt = new_tail.next
                new_tail.next = None
                new_tail = nxt
            else:
                new_tail = new_tail.next
        head_prev = None
        while new_head:
            nxt = new_head.next
            new_head.next = head_prev
            head_prev = new_head
            new_head = nxt
        tail_prev = None
        while new_tail:
            nxt = new_tail.next
            new_tail.next = tail_prev
            tail_prev = new_tail
            new_tail = nxt
        out = head_prev
        while out.next:
            out = out.next
        out.next = tail_prev
        return head_prev
