# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
def display(head):
    arr=[]
    if head==None:
        print("No Data found")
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
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        arr=display(head)
        target=len(arr)-n
        arr1=[]
        for i in range(len(arr)):
            if target!=i:
                arr1.append(arr[i])
        print(arr1)
        arr1=arr1[::-1]
        b1=None
        for i in arr1:
            b1=insert_at_begin(b1,i)
        return b1
        
        