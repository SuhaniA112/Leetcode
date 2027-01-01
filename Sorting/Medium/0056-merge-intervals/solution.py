class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        
        intervals = sorted(intervals)
        fin = []

        for s, e in intervals:
            if not fin or fin[-1][1] < s:
                fin.append([s, e])
            else:
                fin[-1][1] = max(fin[-1][1], e)

        return fin
