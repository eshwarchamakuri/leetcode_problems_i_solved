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
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        arr=display(head)
        result=[]
        temp=list(set(arr))
        for i in temp:
            if arr.count(i)==1:
                result.append(i)
        result=sorted(result)
        d1=None
        for i in result[::-1]:
            d1=insert_at_begin(d1,i)
        return d1