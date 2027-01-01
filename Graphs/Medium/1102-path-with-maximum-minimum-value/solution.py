from heapq import heappush, heappop

class Solution:
    def maximumMinimumPath(self, A: List[List[int]]) -> int:
        DIRS = [[0, 1], [1, 0], [0, -1], [-1, 0]]

        pq = []
        heappush(pq, (-A[0][0], 0, 0))

        n, m = len(A), len(A[0])
        maxscore = A[0][0]

        while pq:
            a, i, j = heappop(pq)
            maxscore = min(maxscore, -a)

            if i == n - 1 and j == m - 1:
                return maxscore

            for di, dj in DIRS:
                newi, newj = i + di, j + dj

                if (0 <= newi < n and 0 <= newj < m
                        and A[newi][newj] >= 0):
                    heappush(pq, (-A[newi][newj], newi, newj))
                    A[newi][newj] = -1

        return maxscore
