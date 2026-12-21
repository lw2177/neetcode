class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        intervals = sorted(intervals)
        before = []
        after = []
        for interval in intervals:
            if not newInterval[1] < interval[0] and not newInterval[0] > interval[1]:
                newInterval[0] = min(newInterval[0], interval[0])
                newInterval[1] = max(newInterval[1], interval[1])
            elif newInterval[0] > interval[1]:
                before.append(interval)
            else:
                after.append(interval)
        return before + [newInterval] + after