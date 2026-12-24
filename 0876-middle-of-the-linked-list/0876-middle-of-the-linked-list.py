# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
def count(head):
    c=0
    if head is None:
        return 0
    else:
        temp=head
        while temp is not None:
            c+=1
            temp=temp.next
    return c
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        c=count(head)
        temp=head
        for i in range(c//2):
            temp=temp.next
        return temp

        
        