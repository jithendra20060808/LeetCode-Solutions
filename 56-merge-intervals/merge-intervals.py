class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        result= []
        intervals.sort()
        s = intervals[0][0]
        e = intervals[0][1]
        for i in range(1,len(intervals)):
            if intervals[i][0] <= e:
                e = max(e,intervals[i][1])
            else:
                result.append([s,e])
                s = intervals[i][0]
                e = intervals[i][1]
        result.append([s,e])
        return result

        