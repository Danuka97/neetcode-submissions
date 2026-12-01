class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        results = []

        top = 0
        bottom = len(matrix) - 1
        left = 0
        right = len(matrix[0]) - 1

        while left <= right and top <= bottom:
            # 1. Traverse from left to right
            for col in range(left,right+1):
                results.append(matrix[top][col])
            top += 1

            # 2. Traverse from top to bottom

            for row in range(top,bottom+1):
                results.append(matrix[row][right])
            right -= 1

            # 3. Traverse from right to left
            if top <= bottom:
                for row in range(right,left-1,-1):
                    results.append(matrix[bottom][row])
            bottom -= 1

            # 4. Traverse from bottom to top
            if left <= right:
                for row in range(bottom,top-1,-1):
                    results.append(matrix[row][left])
            left += 1




        return results