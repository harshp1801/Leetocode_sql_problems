# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev_add = None
        while head:
            nxt = head.next # nxt = {2:{3:{4:{5:None}}}} iter2-> {3:{4:{5:None}}}
            head.next = prev_add # head = {1:None} iter2 -> {2:{1:None}}
            prev_add = head # prev_add = {1:None} prev_add = {2:{1:None}}
            head = nxt #head = {2:so on}
        return prev_add

