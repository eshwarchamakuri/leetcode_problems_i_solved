# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
def store(head):
    store_value=""
    temp=head
    while temp is not None:
        store_value+=str(temp.val)
        temp=temp.next
    return store_value
class Solution:
    def getDecimalValue(self, head: ListNode | None) -> int:
        value=store(head)
        return int(value,2)
        