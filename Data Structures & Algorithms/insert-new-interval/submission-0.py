class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        i, n = 0, len(intervals)
        start, end = newInterval
        result =[]

        while i<n and intervals[i][1]<start:
            result.append(intervals[i])
            i += 1

        while i<n and intervals[i][0]<=end:
            start= min (intervals[i][0], start)
            end = max(intervals[i][1], end)
            i+=1
        result.append([start,end])
        
        while i<n :
            result.append(intervals[i])
            i+=1
        return result

        