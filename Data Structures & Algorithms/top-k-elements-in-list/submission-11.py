class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        arr = []
        for num, count in freq.items():
            arr.append([count, num])
        arr.sort()
        ans = []
        while len(ans) < k:
            ans.append(arr[-1][1])
            arr.remove(arr[-1])
        return ans