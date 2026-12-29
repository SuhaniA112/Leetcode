class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        store = [0] * 101

        for n in nums:
            store[n] += 1

        for i in range(1, len(store)):
            store[i] += store[i - 1]

        res = []

        for n in nums:
            res.append(store[n - 1] if n != 0 else 0)
        
        return res
