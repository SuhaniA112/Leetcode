class Solution:
    def minimumMoves(self, grid: List[List[int]]) -> int:

        memo = {}

        def dfs(state):
            if state in memo:
                return memo[state]

            zeros = [i for i, x in enumerate(state) if x == 0]

            if not zeros:
                return 0

            ans = float('inf')

            for i in zeros:
                for j, stones in enumerate(state):
                    if stones > 1:
                        d = abs(i // 3 - j // 3) + abs(i % 3 - j % 3)

                        new_state = list(state)
                        new_state[j] -= 1
                        new_state[i] += 1

                        ans = min(ans, d + dfs(tuple(new_state)))

            memo[state] = ans
            return ans

        return dfs(tuple(x for row in grid for x in row))
