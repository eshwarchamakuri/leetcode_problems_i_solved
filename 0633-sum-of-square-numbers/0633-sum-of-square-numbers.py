import math
class Solution:
    def judgeSquareSum(self, n: int) -> bool:
        a=0
        b=int(math.sqrt(n))
        while a<=b:
            total=a*a+b*b
            if total==n:
                return True
            elif total<n:
                a+=1
            else:
                b-=1
        else:
            return False