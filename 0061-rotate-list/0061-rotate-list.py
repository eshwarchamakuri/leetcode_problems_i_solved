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
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        arr=display(head)
        store=0
        n=len(arr)
        if n==0:
            return None
        k=k%n
        for i in range(k):
            if len(arr)!=0:
                store=arr[-1]
                arr.pop()
                arr.insert(0,store)
            else:
                break
        b1=None
        for i in arr[::-1]:
            b1=insert_at_begin(b1,i)
        return b1

            