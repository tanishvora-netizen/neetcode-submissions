class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        count=0
        best=0
        for i in range(len(nums)):
            if nums[i]==1:
                count=count+1
            else:
                count=0
            best=max(count,best)

        return best
