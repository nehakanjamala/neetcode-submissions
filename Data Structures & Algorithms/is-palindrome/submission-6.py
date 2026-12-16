class Solution:
    def isPalindrome(self, s: str) -> bool:
        string = s.lower().strip()
        beginning = 0 #index
        end = len(string)-1 #index
        while beginning < end: #raceacar
            print(f"{string[beginning]} and {string[end]}")
            if not string[beginning].isalnum():
                beginning += 1
                continue
            if not string[end].isalnum():
                end -= 1
                continue
            if string[beginning] != string[end]:
                return False
            beginning += 1
            end -= 1
        return True


