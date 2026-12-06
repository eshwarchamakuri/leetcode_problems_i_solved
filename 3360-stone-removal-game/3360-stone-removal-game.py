class Solution:
    def canAliceWin(self, n: int) -> bool:
        lst=[10,9,8,7,6,5,4,3,2,1]
        for i in range(0,10):
            if n>=max(lst):
                n-=max(lst)
                lst.pop(0)
            else:
                break
        return max(lst)%2!=0
    