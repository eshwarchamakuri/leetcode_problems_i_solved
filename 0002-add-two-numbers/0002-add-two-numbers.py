# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        temporary_list=ListNode(0) 
        temp=temporary_list
        remainder=0 
        while l1 is not None or l2 is not None or remainder >0: 
            if l1 is not None: 
                x=l1.val
                l1=l1.next
            else:
                x=0
            if l2 is not None:
                y=l2.val
                l2=l2.next
            else:
                y=0

            total=x+y+remainder 
            remainder=total//10 
            sum_digit=total%10 
            if temp is None:
                temp=ListNode(sum_digit)
            else:
                temp.next=ListNode(sum_digit) 
                temp=temp.next

        return temporary_list.next
        
            

        