class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        expected = len(nums)
        actual = 0
        for i in range(len(nums)):
            expected += i
            actual += nums[i]
        
        return expected - actual