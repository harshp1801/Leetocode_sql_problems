# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head
        curr = head
        even = ListNode(0)
        temp = even
        even.next = head.next
        while curr and curr.next: #[1,2,3,4]
            if curr.next.next:
                curr.next = curr.next.next # next 1->2 becomes = 1->3
            else:
                even.next = curr.next
                curr.next = None
                break
            curr = curr.next #3
            even = even.next #2->3
            even.next = curr.next #3->4
        odd = head
        while not odd.next is None:
            odd = odd.next
        odd.next = temp.next
        return head