class Solution(object):
    def searchMatrix(self, matrix, target):
        l = 0 
        r = len(matrix) - 1

        while l <= r:
            m = (l+r) // 2
            ll = 0
            rr = len(matrix[m]) - 1
            if target < matrix[m][ll]:
                r = m - 1
            elif target > matrix[m][rr]:
                l = m + 1
            else:
                while ll <= rr:
                    mm = (ll+rr) // 2
                    if matrix[m][mm] == target:
                        return True
                    else:
                        if matrix[m][mm] < target:
                            ll = mm + 1
                        elif matrix[m][mm] > target:
                            rr = mm - 1

                return False
        return False
    
        