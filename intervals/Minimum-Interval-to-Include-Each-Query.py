#Question -> https://neetcode.io/problems/minimum-interval-including-query/question

"""
My code that I came up with: This fails because the val_idx_map if there are two queries of same value then we are overriding the ans, we can fix that but it's still bad TC.
Trying to understand what is the correct solution.

def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        
    res = [0] * len(queries)
    val_idx_map = {v:i for i, v in enumerate(queries)}
    intervals.sort()
    queries.sort()

    for q in queries:

        min_interval_length = float("inf")

        for i in range(len(intervals)):
            
            if intervals[i][0] <= q <= intervals[i][1]:
                interval_length = (intervals[i][1] - intervals[i][0]) + 1
                min_interval_length = min(interval_length, min_interval_length)
            
            if intervals[i][0] > q:
                break

        res[val_idx_map[q]] = -1 if min_interval_length == float("inf") else min_interval_length
    
    return res

"""
#Claude's ans

"""
The intuition is that without going through each interval for every query, this solution will get the ans.
"""

import heapq

def minInterval(intervals: list[list[int]], queries: list[int]) -> list[int]:

    query_length_map = {}
    intervals.sort()
    minHeap = []
    i = 0

    for q in sorted(set(queries)):

        while i < len(intervals) and intervals[i][0] <= q:
            l , r = intervals[i]
            heapq.heappush(minHeap, ((r - l) + 1, r))
            i += 1
        
        while minHeap and minHeap[0][1] < q:
            heapq.heappop(minHeap)

        query_length_map[q] = minHeap[0][0] if minHeap else -1
    
    return [query_length_map[q] for q in queries]


minInterval(intervals=[[4,5],[5,8],[1,9],[8,10],[1,6]], queries=[7,9,3,9,3])