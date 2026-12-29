class Solution:
    def smallestNumber(self, n: int, t: int) -> int:
        
        for i in range(n,101):
            product=1
            prev=i
            while i!=0:
                rev=i%10
                product*=rev
                i//=10
            print(prev,product)
            if product%t==0:
                return prev
        