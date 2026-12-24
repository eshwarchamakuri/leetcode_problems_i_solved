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
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        arr=display(head)
        odd=[]
        even=[]
        for i in range(len(arr)):
            if i%2==1:
                odd.append(arr[i])
            else:
                even.append(arr[i])
        arr=even+odd
        print(arr)
        head=None
        for i in arr[::-1]:
            head=insert_at_begin(head,i)
        return head
        
        