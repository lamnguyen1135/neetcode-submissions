# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        dummy = ListNode()
        current = dummy
        remainder = 0
        while l1 or l2 or remainder != 0:
            valueOne = 0
            valueTwo = 0
            if l1:
                valueOne = l1.val
                l1 = l1.next
            if l2:
                valueTwo = l2.val
                l2 = l2.next

            
                
            temp = valueOne + valueTwo
            if remainder != 0:
                temp += 1
                remainder -= 1
            num = (temp) % 10
            
            remainder = temp//10
            current.next = ListNode(num)
            current = current.next
            

        return dummy.next

