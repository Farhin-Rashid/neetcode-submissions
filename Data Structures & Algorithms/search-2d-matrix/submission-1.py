class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for lst in matrix:
            if target > lst[-1]:
                continue
            elif target in lst:
                return True
            else:
                return False
        return False