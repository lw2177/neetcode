class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        ans = r
        while l <= r:
            print(l, r)
            m = (l + r)//2 #rate
            print(m)
            count = 0
            for pile in piles:
                count += math.ceil(float(pile) / m)
            if count <= h:
                ans = m
                r = m - 1
            else:
                l = m + 1
        return ans