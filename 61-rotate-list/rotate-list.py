# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if head is None or head.next is None: return head
        temp = head
        flg = 0
        while temp:
            temp = temp.next
            flg+=1
        if k>flg:
            k = k%flg
        for i in range(k):
            fast = head
            while fast.next.next:
                fast = fast.next
            temp = fast.next
            fast.next = None
            temp.next = head
            head = temp
        return head

        