class Solution:
    def buildArray(self, target: list[int], n: int) -> list[str]:

        index = 0
        res = []

        for i in range(1, n + 1):

            res.append("Push")
            if i != target[index]:
                res.append("Pop")
            else:
                index += 1

            print(index)
            if index >= len(target):
                break

        return res
