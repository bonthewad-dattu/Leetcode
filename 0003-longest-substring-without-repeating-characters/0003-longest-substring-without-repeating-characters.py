class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_length = 0
        for i in range(len(s)):
            unique = set()
            for j in range(i,len(s)):
                if s[j] in unique:
                    break
                unique.add(s[j])
            max_length = max(max_length,len(unique))
        return max_length    





        