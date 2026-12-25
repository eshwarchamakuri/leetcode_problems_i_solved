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
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        arr=display(head)
        left=left-1
        right=right-1
        while left<=right:
            arr[left],arr[right]=arr[right],arr[left]
            left+=1
            right-=1

        head=None
        for i in arr[::-1]:
            head=insert_at_begin(head,i)
        return head