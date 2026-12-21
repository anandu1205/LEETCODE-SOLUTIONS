class Solution:
    def minimumTime(self, time: List[int], totalTrips: int) -> int:
        l = min(time)
        r = min(time) * totalTrips
        ans = float('inf')

        while l <= r:
            mid = (l + r) // 2
            trips_made = 0

            for t in time:
                trips_made += mid // t

            if trips_made >= totalTrips:
                ans = min(ans, mid)
                r = mid - 1
            else:
                l = mid + 1

        return ans