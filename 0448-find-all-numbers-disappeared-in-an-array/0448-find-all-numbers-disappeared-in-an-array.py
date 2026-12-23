class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:

        n = len(nums)
        arr = set(nums)
        result = []
        for i in range(1,n+1):
            if i not in arr:
                result.append(i)
        return result            


        