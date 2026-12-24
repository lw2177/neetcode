class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zeroes = 0
        product = 1
        for num in nums:
            if num == 0:
                zeroes += 1
            else:
                product = product * num
        ans = []
        if zeroes > 1:
            return [0] * len(nums)
        if zeroes == 1:
            for num in nums:
                if num == 0:
                    ans.append(product)
                else:
                    ans.append(0)
        else:
            for num in nums:
                ans.append(product // num)
        return ans