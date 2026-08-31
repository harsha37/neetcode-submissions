# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #mid of LL
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        prev = None
        node = slow.next
        slow.next = None
        while node:
            nxt = node.next
            node.next = prev
            prev = node
            node = nxt

        first = head
        second = prev

        while second:
            tmp1 = first.next
            tmp2 = second.next

            first.next, second.next = second, tmp1

            first = tmp1
            second = tmp2
            
