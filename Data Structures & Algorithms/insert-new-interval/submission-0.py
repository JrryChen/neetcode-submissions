import heapq

class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        n = len(intervals)
        i = 0
        res = []

        while i < n and intervals[i][1] < newInterval[0]: # add intervals that end before newInterval starts so no merge
            res.append(intervals[i])
            i += 1

        while i < n and intervals[i][0] <= newInterval[1]: # new interval ends within this interval so merge
            newInterval[0] = min(newInterval[0], intervals[i][0])
            newInterval[1] = max(newInterval[1], intervals[i][1])
            i += 1
        # add this new interval in
        res.append(newInterval)

        while i < n:
            res.append(intervals[i])
            i += 1
        
        return res