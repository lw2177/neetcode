class Solution:
    def canJump(self, nums: List[int]) -> bool:
        if len(nums) == 1:
            return True
        furthest = 0
        for i in range(len(nums)-1):
            if i > furthest:
                return False
            if i + nums[i] >= len(nums)-1:
                return True
            furthest = max(furthest, i + nums[i])
        return False