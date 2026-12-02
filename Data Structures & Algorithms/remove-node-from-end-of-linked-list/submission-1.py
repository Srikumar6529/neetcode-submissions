# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if head is None:
            return head
        
        elements = []
        while head:
            elements.append(head)
            head = head.next
        if len(elements)==1:
            return None
        if len(elements) == n:
            return elements[1]
        curr = elements[-n]
        elements[-n-1].next = curr.next
        return elements[0]