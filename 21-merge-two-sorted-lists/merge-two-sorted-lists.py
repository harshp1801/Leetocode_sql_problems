# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        l1_ = list1
        l2_ = list2
        new_node_ = ListNode(0)
        output_ = new_node_
        while l1_ and l2_:
            print(output_)
            if l1_.val>=l2_.val:
                nxt = l2_.next
                l2_.next = None
                new_node_.next = l2_
                l2_ = nxt
            elif l2_.val>=l1_.val:
                nxt = l1_.next
                l1_.next = None
                new_node_.next = l1_
                l1_ = nxt
            new_node_ = new_node_.next
        if l1_:
            new_node_.next = l1_
            new_node_ = new_node_.next
        if l2_:
            new_node_.next = l2_
            new_node_ = new_node_.next
        return output_.next
            

