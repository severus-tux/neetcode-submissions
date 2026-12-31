# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        
        if not head or not head.next:
            return False
        
        runner = head
        skipper = head.next

        while runner != skipper:
            if not skipper.next or not skipper.next.next:
                return False
            skipper = skipper.next.next
            runner = runner.next
        
        return True