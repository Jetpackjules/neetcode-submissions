class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        out = []
        # NEVER ASSUME SORTED!
        intervals.sort(key = lambda x: x[0]) # sort by start, lambda unnecessary lol
        for start, end in intervals:
            if not out:
                out.append([start, end])
                continue
            
            
            if start <= out[-1][1]:
                # overlapping!
                # update to largest end
                out[-1][1] = max(out[-1][1], end)
            else:
                # Not overlapping:
                out.append([start,end])
        return out
            