# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(None, head)

        k = head
        i = 1
        while i < n:
            k = k.next
            i += 1

        prev = dummy
        curr = head
        nxt = curr.next
        while k.next:
            prev = curr
            curr = curr.next
            nxt = curr.next
            k = k.next
        prev.next = nxt
        return dummy.next
        