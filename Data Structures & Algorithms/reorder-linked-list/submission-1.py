# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head is None:
            return head
        slow, fast = head, head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        second = slow.next # we have second list head
        slow.next = None #list is broken into 2 halves

        #reverse the second list
        prev = None 
        while second:
            t = second.next
            second.next = prev
            prev = second
            second = t
        
        #merging
        first, second = head, prev
        while second:
            t1,t2 = first.next, second.next
            first.next = second
            second.next = t1
            first, second = t1, t2