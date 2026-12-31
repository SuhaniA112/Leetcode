from collections import defaultdict

class Solution:
    def maxNumberOfFamilies(self, n: int, reservedSeats: list[list[int]]) -> int:
        
        rows = defaultdict(set)

        for r, s in reservedSeats:
            if 2 <= s <= 9:
                rows[r].add(s)
        
        total = 2 * (n - len(rows))

        for seats in rows.values():
            left = not any(s in seats for s in [2, 3, 4, 5])
            mid = not any(s in seats for s in [4, 5, 6, 7])
            right = not any(s in seats for s in [6, 7, 8, 9])

            if left and right:
                total += 2
            elif left or right or mid:
                total += 1

        return total
