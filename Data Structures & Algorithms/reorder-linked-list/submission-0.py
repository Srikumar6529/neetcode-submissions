# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head is None:
            return head
        elements = []
        n = 0
        while head != None:
            elements.append(head)
            head = head.next
            n += 1
        
        if n%2 == 0:
            #n is even we can do proper restrucuring
            for i in range(n//2):
                elements[i].next = elements[-i-1]
                if i!=(n//2 - 1):
                    elements[-i-1].next = elements[i+1]
            elements[n//2].next = None
            #return elements[0]
        else:
            for i in range(n//2 + 1):
                elements[i].next = elements[-i-1]
                if i!=(n//2):
                    elements[-i-1].next = elements[i+1]
            elements[n//2].next = None
            #return elements[0]
        

