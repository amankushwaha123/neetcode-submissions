# binary search with iterative method
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        t = 0
        b = len(matrix)-1
        while(t <= b):
            mid = (t+b)//2
            if target < matrix[mid][0]:
                b = mid-1
            elif target > matrix[mid][len(matrix[mid])-1]:
                t = mid+1
            elif matrix[mid][0] <= target <= matrix[mid][len(matrix[mid])-1]:
                sc = 0
                ec = len(matrix[mid])-1
                while(sc <= ec):
                    rmid = (sc+ec)//2
                    if target < matrix[mid][rmid]:
                        ec = rmid-1
                    elif target > matrix[mid][rmid]:
                        sc = rmid+1
                    else:
                        return True
                return False
            # else:
            #     return False
        return False
        