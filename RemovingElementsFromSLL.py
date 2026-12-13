# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        if head == None:
            return None
        i = head
        prev = None
        j = head.next
        while i != None:
            if i.val == val:
                if prev == None:
                    head = j
                else:
                    prev.next = j
            else:
                prev = i
            i = j
            if j != None:
                j = j.next
        return head
        
        
