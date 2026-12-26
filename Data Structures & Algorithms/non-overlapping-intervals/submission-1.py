class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals = sorted(intervals, key = lambda x: x[0])
        n = len(intervals)
        i = 1
        res = 0
        while i < n:
            if intervals[i][0] < intervals[i-1][1]:
                # keep the interval that ends earlier
                if intervals[i-1][1] <= intervals[i][1]:
                    intervals[i] = intervals[i-1]
                res += 1
            i += 1
        return res