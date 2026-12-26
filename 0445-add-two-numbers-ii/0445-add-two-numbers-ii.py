# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
def display(head):
    s=""
    if head is None:
        return s
    else:
        temp=head
        while temp is not None:
            s+=str(temp.val)
            temp=temp.next
    return s
def insert_at_begin(head,data):
    new_node=ListNode(data)
    new_node.next=head
    head=new_node
    return head

class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        s1=display(l1)
        s2=display(l2)
        s1=str(int(s1)+int(s2))
        head=None
        for i in s1[::-1]:
            head=insert_at_begin(head,int(i))
        return head
