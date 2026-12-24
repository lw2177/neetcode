class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        arr = [] #list of lists, [count, num]
        for num, count in freq.items():
            arr.append([count, num])
        arr = sorted(arr)
        ans = []
        while len(ans) < k:
            largest = arr.pop()[1]
            ans.append(largest)
        return ans