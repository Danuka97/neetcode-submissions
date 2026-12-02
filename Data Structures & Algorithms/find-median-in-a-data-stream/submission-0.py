import heapq
class MedianFinder:

    def __init__(self):
        self.small = []
        self.large = []
        

    def addNum(self, num: int) -> None:
        if not self.small or num <= -self.small[0]:
            heapq.heappush(self.small, -num)
        else:
            heapq.heappush(self.large, num)

        if len(self.small) > len(self.large) + 1:
            small = -heapq.heappop(self.small)
            heapq.heappush(self.large, small)
        elif len(self.large) > len(self.small):
            large = heapq.heappop(self.large)
            heapq.heappush(self.small, -large)

    def findMedian(self) -> float:
        total = len(self.small) + len(self.large)
        if total % 2 == 0:
            return (-self.small[0] + self.large[0])/2

        else:
            return -self.small[0]

        
        