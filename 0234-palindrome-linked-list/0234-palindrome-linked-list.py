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

class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        arr=display(head)
        return arr==arr[::-1]