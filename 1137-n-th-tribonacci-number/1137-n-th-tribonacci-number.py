from  functools import cache
@cache
def tri(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    elif n==2:
        return 1
    else:
        return tri(n-1)+tri(n-2)+tri(n-3)
class Solution:
    def tribonacci(self, n: int) -> int:
       return tri(n)