import math


class Solution:

    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # Helper function to calculate Least Common Multiple (LCM)
        def lcm(x, y):
            return (x * y) // math.gcd(x, y)

        # Precompute pairwise and triple LCMs
        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        # Counts how many ugly numbers are <= num using Inclusion-Exclusion
        def count_ugly(num):
            return (
                (num // a)
                + (num // b)
                + (num // c)
                - (num // ab)
                - (num // bc)
                - (num // ac)
                + (num // abc)
            )

        # Binary search boundaries
        left = 1
        right = 2 * (10**9)

        while left < right:
            mid = left + (right - left) // 2
            if count_ugly(mid) < n:
                left = mid + 1
            else:
                right = mid

        return left
