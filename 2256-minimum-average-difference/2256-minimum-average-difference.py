class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        left=0
        right=sum(nums)
        min_avg=float('inf')
        min_index=0
        for i in range(len(nums)):
            left+=nums[i]
            right-=nums[i]
            
            left_avg=left//(i+1)
            if (len(nums)-i-1)==0:
                right_avg=0
            else:
                right_avg=right//(len(nums)-i-1)
            avg=abs(left_avg-right_avg)
            if avg<min_avg:
                min_avg=avg
                min_index=i
        return min_index

