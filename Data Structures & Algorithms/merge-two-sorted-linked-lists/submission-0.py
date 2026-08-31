# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        new_node = ListNode(None)
        tmp = new_node
        one = list1
        two = list2

        while one and two:
            if one.val < two.val:
                tmp.next = one
                tmp = tmp.next
                one = one.next
            else:
                tmp.next = two
                tmp = tmp.next
                two = two.next
        if one:
            tmp.next = one
        else:
            tmp.next = two
        return new_node.next
        
