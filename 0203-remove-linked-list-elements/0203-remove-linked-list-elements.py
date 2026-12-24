# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
def found(head,val):
    empty_node=ListNode(0)
    empty_node.next=head
    prev=empty_node
    temp=head
    while temp is not None:
        if temp.val==val:
            prev.next=temp.next
        else:
            prev=temp
        temp=temp.next
    return empty_node.next
        

class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        return found(head,val)