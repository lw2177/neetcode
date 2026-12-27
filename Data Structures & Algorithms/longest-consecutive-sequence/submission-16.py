class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        nums = sorted(list(set(nums)))
        maxCount = 1
        currCount = 1
        for i in range(len(nums)-1):
            if nums[i] + 1 == nums[i+1]:
                currCount += 1
                maxCount = max(maxCount, currCount)
            else:
                currCount = 1
        return maxCount