class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])

        lx, rx = 0, m - 1

        while lx <= rx:
            mx = lx + (rx - lx + 1) // 2
            if matrix[mx][0] > target:
                rx = mx - 1
            elif matrix[mx][-1] < target:
                lx = mx + 1
            else:
                break
        
        if lx > rx:
            return False

        ly, ry = 0, n - 1
        while ly <= ry:
            my = ly + (ry - ly + 1) // 2
            if matrix[mx][my] > target:
                ry = my - 1
            elif matrix[mx][my] < target:
                ly = my + 1
            else:
                return True
        
        return False