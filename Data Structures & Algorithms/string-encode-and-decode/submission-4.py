class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = []
        for string in strs:
            encoded.append(f"{len(string)}${string}")
        return "".join(encoded)

    def decode(self, s: str) -> List[str]:
        result = []
        # 50$Hello5$World
        i = 0
        while i < len(s):
            j = i
            while s[j] != "$":
                j +=1
            length = int(s[i:j]) #start to not including end
            string = s[j+1:j+length+1]
            i = j+length+1
            result.append(string)
        return result