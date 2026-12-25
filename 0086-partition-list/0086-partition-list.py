# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
def display(head):
    arr=[]
    if head is None:
        return arr
    else:
        temp=head
        while temp is not None:
            arr.append(temp.val)
            temp=temp.next
    return arr
def insert_at_begin(head,data):
    new_node=ListNode(data)
    new_node.next=head
    head=new_node
    return head

class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        arr=display(head)
        less=[val for val in arr if val<x]
        greater=[val for val in arr if val>=x]
        store=less+greater
        head=None
        for i in store[::-1]:
            head=insert_at_begin(head,i)
        return head
        