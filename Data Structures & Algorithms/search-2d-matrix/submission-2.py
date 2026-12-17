class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rs = 0
        cs = len(matrix[rs])-1
        while rs < len(matrix) and cs >= 0:
            if target > matrix[rs][cs]:
                rs += 1
            elif target < matrix[rs][cs]:
                cs -= 1
            else:
                return True
        return False
        