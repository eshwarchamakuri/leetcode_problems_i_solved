# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
def explore(head,lst):
    if head is None:
        return []
    else:
        temp=head
        while temp is not None:
            lst.append(temp.val)
            temp=temp.next
    return lst
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        lst=explore(head,[])
        k=len(lst)//2
        lst1=lst[:k]
        lst2=(lst[k:])[::-1]
        max_num=0
        for i in range(k):
            max_num=max(max_num,lst1[i]+lst2[i])
        return max_num
        