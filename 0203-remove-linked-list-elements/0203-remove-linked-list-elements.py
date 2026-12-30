# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
def found(head,val):
    new_node=ListNode(0)
    new_node.next=head
    prev=new_node
    temp=head
    while temp is not None:
        if temp.val==val:
            prev.next=temp.next
        else:
            prev=temp
        temp=temp.next
    return new_node.next
        

class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        return found(head,val)