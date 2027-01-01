class Solution:
    def canJump(self, nums: List[int]) -> bool:
        furthest = 0
        if len(nums) == 1:
            return True
        for i in range(len(nums)-1):
            if furthest < i:
                return False
            if i + nums[i] >= len(nums)-1:
                return True
            furthest = max(furthest, i + nums[i])
        return False