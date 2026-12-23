class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        count=0
        best=0
        for i in range(len(nums)):
            count=count+max(nums[i],0)
            best=max(count,best)
            if nums[i]==0:
                count=0
        return best