from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        words = defaultdict(list) #pattern : list of words
        for string in strs:
            freq = [0]*26
            for char in string:
                freq[ord(char)-ord("a")] += 1 #calc pattern for the string
            words[tuple(freq)].append(string) #add word to that pattern
        return list(words.values())
                


