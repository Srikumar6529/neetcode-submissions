# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None:
            return head
        elements = [head]
        curr = head
        while curr.next != None:
            curr = curr.next
            elements = [curr] + elements
        
        for i in range(1,len(elements)):
            elements[i-1].next = elements[i]
        elements[-1].next = None

        return elements[0]


        