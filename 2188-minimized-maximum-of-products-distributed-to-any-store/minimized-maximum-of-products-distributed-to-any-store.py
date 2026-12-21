class Solution:
    def minimizedMaximum(self, n: int, quantities: list[int]) -> int:
        l = 1
        r = max(quantities)
        ans = float('inf')

        while l <= r:
            mid = (l + r) // 2
            no_of_shops = 0

            for quantity in quantities:
                no_of_shops += (quantity + mid - 1) // mid

            if no_of_shops <= n:
                ans = min(ans, mid)
                r = mid - 1
            else:
                l = mid + 1

        return ans