# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
def get_elements(lists):
    arr=[]
    for head in lists:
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
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        arr=get_elements(lists)
        arr=(sorted(arr))[::-1]
        head=None
        for i in arr:
            head=insert_at_begin(head,i)
        return head
