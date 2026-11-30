# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        seen = set()

        while head is not None:
            seen.add(head.val)
            head = head.next
            if head is not None and head.val in seen and head.next is not None:
                return True
        return False

