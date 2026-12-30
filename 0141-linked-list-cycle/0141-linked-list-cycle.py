# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None
def count(head):
    count=0
    temp=head
    while count !=100000 and temp is not None:
        count+=1
        temp=temp.next
    return count

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        Node_visited=count(head)
        if Node_visited==100000:
            return True
        else:
            return False