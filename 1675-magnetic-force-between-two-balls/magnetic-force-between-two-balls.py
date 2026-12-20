class Solution:
    def maxDistance(self, position: List[int], m: int) -> int:
        position.sort()

        l = 1
        r = position[-1] - position[0]
        ans = -1

        while l <= r:
            mid = (l + r) // 2
            positions = position[0]
            balls = 1

            for p in position[1:]:
                if p - positions >= mid:
                    positions = p
                    balls += 1

            if balls >= m:
                ans = max(ans, mid)
                l = mid + 1
            else:
                r = mid - 1

        return ans