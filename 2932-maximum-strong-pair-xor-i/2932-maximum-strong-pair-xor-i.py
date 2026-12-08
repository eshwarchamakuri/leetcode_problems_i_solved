class Solution:
    def maximumStrongPairXor(self, nums: List[int]) -> int:
        max_pair=float("-inf")
        for x in nums:
            for y in nums:
                if abs(x-y)<=min(x,y):
                    result=x^y
                    if result>max_pair:
                        max_pair=result
        return max_pair