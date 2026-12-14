from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        words = defaultdict(list)
        for string in strs:
            freq = defaultdict(int)
            for char in string:
                freq[char] += 1
            key = tuple(sorted(freq.items()))
            words[key].append(string)
        return list(words.values())