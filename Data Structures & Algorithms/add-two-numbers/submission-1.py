# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        if not l1 and not l2:
            return None
        if not l1:
            return l2
        if not l2:
            return l1
        num1 = 0
        c1 = 0
        while l1:
            num1 += (10**c1)*l1.val
            c1+=1
            l1 = l1.next

        num2 = 0
        c2 = 0
        while l2:
            num2 += (10**c2) * l2.val
            c2+=1
            l2 = l2.next

        ans = num1 + num2
        elements = []
        for c in str(ans):
            elements = [ListNode(c)] + elements
        
        head = elements[0]
        for i in range(len(elements)-1):
            elements[i].next = elements[i+1]
        elements[-1].next = None
        return head