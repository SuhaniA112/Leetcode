class Solution:
    def largestPalindromic(self, num: str) -> str:
        arr = [0] * 10
        for n in num:
            arr[int(n)] += 1

        parts = []
        for i in range(9, 0, -1):
            parts.append(str(i) * (arr[i] // 2))
            arr[i] %= 2

        left = "".join(parts)

        if left:
            left += "0" * (arr[0] // 2)
            arr[0] %= 2

        mid = ""
        for i in range(9, -1, -1):
            if arr[i] > 0:
                mid = str(i)
                break

        result = left + mid + left[::-1]
        return result if result else "0"
