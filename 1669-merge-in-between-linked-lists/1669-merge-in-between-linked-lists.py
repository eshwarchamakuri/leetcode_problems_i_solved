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
    def mergeInBetween(self, list1: ListNode, a: int, b: int, list2: ListNode) -> ListNode:
        lst1=display(list1)
        lst2=display(list2)
        vilan=[i for i in range(a,b+1)]
        temp=[]
        for i in range(len(lst1)):
            if i not in vilan:
                temp.append(lst1[i])
        for i in range(len(lst2)):
            temp.insert(a+i,lst2[i])
        head=None
        for i in temp[::-1]:
            head=insert_at_begin(head,i)
        return head