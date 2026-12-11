class Solution:
    from collections import defaultdict
    def isAnagram(self, s: str, t: str) -> bool:
        frequency_s = defaultdict(int)
        frequency_t = defaultdict(int)
        if len(s) != len(t):
            return False
        # count frequencies for each string
        for char in s:
            frequency_s[char] += 1
        for char in t:
            frequency_t[char] += 1
        # compare
        for char,count in frequency_s.items():
            if char not in frequency_t:
                return False
            if count != frequency_t[char]:
                return False
        return True



        