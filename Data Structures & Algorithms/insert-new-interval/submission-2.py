class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        before = []
        after = []
        for interval in intervals:
            if not newInterval[1] < interval[0] and not newInterval[0] > interval[1]:
                newInterval = [min(interval[0], newInterval[0]), max(interval[1], newInterval[1])]
            elif interval[1] < newInterval[0]:
                before.append(interval)
            else:
                after.append(interval)
        return before + [newInterval] + after
