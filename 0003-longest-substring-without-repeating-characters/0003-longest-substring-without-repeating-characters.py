class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_length = 0
        for i in range(len(s)):
            set_1 = set()
            for j in range(i,len(s)):
                if s[j] in set_1:
                    break
                set_1.add(s[j])
            max_length = max(max_length, len(set_1))
        return max_length



        