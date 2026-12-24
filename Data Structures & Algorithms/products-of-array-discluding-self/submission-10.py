class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zeroes = 0
        zero_index = []
        without_zeroes = 1
        for num in nums:
            if num == 0:
                zeroes += 1
            else:
                without_zeroes = without_zeroes * num
        ans = []
        if zeroes > 1:
            return [0] * len(nums)
        elif zeroes == 1:
            for i in range(len(nums)):
                if nums[i] != 0:
                    ans.append(0)
                else:
                    ans.append(without_zeroes)
        else:
            for i in range(len(nums)):
                ans.append(int(without_zeroes/nums[i]))
        return ans