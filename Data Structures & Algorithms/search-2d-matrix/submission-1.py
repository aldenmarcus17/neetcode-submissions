class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # row search
        l, r = 0, len(matrix) - 1

        targetRow = None
        while l <= r:
            mid = l + (r - l) // 2

            if mid == len(matrix) - 1:
                targetRow = mid
                break
            elif matrix[mid][0] <= target < matrix[mid + 1][0]:
                targetRow = mid
                break
            elif target < matrix[mid][0]:
                r = mid - 1
            else:
                l = mid + 1
        
        if targetRow is None:
            return False

        row = matrix[targetRow]
        l, r = 0, len(row) - 1

        while l <= r:
            mid = l + (r - l) // 2

            if row[mid] == target:
                return True
            elif target < row[mid]:
                r = mid - 1
            else:
                l = mid + 1
        
        return False