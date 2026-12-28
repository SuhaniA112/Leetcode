class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        
        unique = set(nums)
        all_vals = set(range(1, len(nums) + 1))

        missing = (all_vals - unique).pop()

        duplicate = sum(nums) - sum(unique)

        return [duplicate, missing]
