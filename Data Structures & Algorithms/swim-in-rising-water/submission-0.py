import heapq

class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:

        n = len(grid)

        heap = [(grid[0][0], 0, 0)]
        visited = {(0, 0)}

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        while heap:
            cost, r, c = heapq.heappop(heap)

            if r == n - 1 and c == n - 1:
                return cost

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                if (0 <= nr < n and
                    0 <= nc < n and
                    (nr, nc) not in visited):

                    new_cost = max(cost, grid[nr][nc])

                    heapq.heappush(heap, (new_cost, nr, nc))
                    visited.add((nr, nc))