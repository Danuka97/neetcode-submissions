
class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        results = []

        for start, end in intervals:
            newStart, newEnd = newInterval

            if end < newStart:
                results.append([start, end])

            elif start > newEnd:
                results.append(newInterval)
                newInterval = [start, end]

            else:
                newInterval = [
                    min(start, newStart),
                    max(end, newEnd)
                ]

        results.append(newInterval)
        return results
