class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        result=[]
        for i in range(len(prices)):
            enter=prices[i]
            for j in range(i+1,len(prices)):
                if prices[j]<=prices[i]:
                    enter=prices[i]-prices[j]
                    break
            result.append(enter)
        return result