# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
def replace(head):
    if head is None:
        return head
    else:
        temp=head
        prev=None
        while temp is not None and temp.next is not None:
            first=temp
            second=temp.next

            first.next=second.next
            second.next=first

            if prev is not None:
                prev.next=second
            else:
                head=second
            prev=first
            temp=temp.next
        return head
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        return replace(head)