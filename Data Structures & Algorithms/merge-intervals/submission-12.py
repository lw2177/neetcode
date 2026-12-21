class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        groups = []
        intervals = sorted(intervals)
        for interval in intervals:
            if groups and groups[-1][1] >= interval[0]:
                groups[-1][1] = max(groups[-1][1], interval[1])
            else:
                groups.append(interval)
        return groups