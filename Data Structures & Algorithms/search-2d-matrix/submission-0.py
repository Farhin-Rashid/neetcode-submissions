class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for _ in range(len(matrix)):
            lst = matrix.pop(0)
            if target in lst:
                return True

        return False