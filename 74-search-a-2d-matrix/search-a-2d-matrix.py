class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False

        m, n = len(matrix), len(matrix[0])
        l, r = 0, m * n - 1

        while l <= r:
            mid = (l + r) // 2
            midr, midc = divmod(mid, n)  # same as mid // n, mid % n
            val = matrix[midr][midc]

            if val < target:
                l = mid + 1
            elif val > target:
                r = mid - 1
            else:
                return True

        return False