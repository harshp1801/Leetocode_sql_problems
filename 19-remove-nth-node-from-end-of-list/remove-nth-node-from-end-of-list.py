# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        if head is None:
            return head
        counter = 1
        temp = head
        while temp.next:
            temp = temp.next
            counter +=1
        if counter == n:
            return head.next
        n = counter-n
        new_head = head
        for i in range(n):
            if i == n-1:
                new_head.next = new_head.next.next
                break
            new_head = new_head.next
        return head
