class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda pairs:pairs[1])
        ans = 0
        lastEnd = intervals[0][1]
        for i in range(1, len(intervals)):
            if lastEnd > intervals[i][0]:
                ans += 1
            else:
                lastEnd = intervals[i][1]
        return ans