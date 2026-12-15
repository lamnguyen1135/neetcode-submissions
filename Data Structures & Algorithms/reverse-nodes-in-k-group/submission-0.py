# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode()
        dummyCurr = dummy
        cur = head
        while cur:
            begining = cur
            for i in range(k-1):
                cur = cur.next
                if cur == None:
                    dummyCurr.next = begining
                    return dummy.next
            
            tmp = cur.next
            cur.next = None
            dummyCurr.next = self.reverseList(begining)
            while dummyCurr.next:
                dummyCurr = dummyCurr.next
            cur = tmp
        return dummy.next
    
    def reverseList(self, head):
        if not head:
            return None
        prev = None
        cur = head
        while cur:
            tmp = cur.next
            cur.next = prev
            prev = cur
            cur = tmp
        return prev