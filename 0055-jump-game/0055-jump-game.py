class Solution:
    def canJump(self, nums: list[int]) -> bool:
        n = len(nums)
        final = n-1
        for i in range(n-2,-1,-1):
            if i+nums[i] >= final:
                final = i
        if final == 0:
            return True
        else:
            return False
