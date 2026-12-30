# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None
def cycle(head):
    first=head
    last=head
    while last and last.next:
        first=first.next
        last=last.next.next
        if first==last:
            return True
    else:
        return False

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        return cycle(head)