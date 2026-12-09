class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        for T in range(k):
            update=nums.copy()
            for i in range(len(nums)):
                if i>0 and nums[i]>nums[i-1]:
                    update[i]+=1
                if i<len(nums)-1 and nums[i]<=nums[i+1]:
                    update[i]-=1
            nums=update
        return nums