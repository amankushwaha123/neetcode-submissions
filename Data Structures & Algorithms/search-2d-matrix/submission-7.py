class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        return self.searchRows(matrix, target, 0, len(matrix) - 1)
    def searchRows(self, matrix, target, t, b):
        if t > b:
            return False
        
        mid = (t + b) // 2
        
        if target < matrix[mid][0]:
            return self.searchRows(matrix, target, t, mid - 1)
        elif target > matrix[mid][len(matrix[mid]) - 1]:
            return self.searchRows(matrix, target, mid + 1, b)
        else:
            return self.searchCols(matrix, target, mid, 0, len(matrix[mid]) - 1)

    
    def searchCols(self, matrix, target, row, sc, ec):
        if sc > ec:
            return False
        
        rmid = (sc + ec) // 2
        
        if target < matrix[row][rmid]:
            return self.searchCols(matrix, target, row, sc, rmid - 1)
        elif target > matrix[row][rmid]:
            return self.searchCols(matrix, target, row, rmid + 1, ec)
        else:
            return True
        
        