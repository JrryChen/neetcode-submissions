class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if len(intervals) == 1:
            return intervals
        
        n = len(intervals)
        i = 1
        res = []
        # first need to sort
        intervals = sorted(intervals, key=lambda x: x[0])

        while i < n:
            if intervals[i - 1][1] >= intervals[i][0]: # intervals overlap
                intervals[i][0] = min(intervals[i][0], intervals[i-1][0])
                intervals[i][1] = max(intervals[i][1], intervals[i-1][1])
            else:
                res.append(intervals[i-1])
            i += 1
        res.append(intervals[i-1])
        return res