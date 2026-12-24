# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
def display(head):
    arr=[]
    if head==None:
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
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        b1=head
        arr=display(b1)
        arr1=[]
        for i in arr:
            if i not in arr1:
                arr1.append(i)
        arr1=arr1[::-1]
        b2=None
        for i in arr1:
            b2=insert_at_begin(b2,i)
        return b2