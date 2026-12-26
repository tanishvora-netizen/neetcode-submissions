class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        count=0
        best=0
        for num in nums:
            if num==1:
                count=count+1
                best=max(count,best)
            if num==0:
                count=0
        return best
                