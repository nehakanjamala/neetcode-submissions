class Solution:
    def encode(self, strs: List[str]) -> str:
        encoded = []
        for string in strs: #[Hello,World]
            encoded.append(f"{len(string)}${string}") #[5$Hello, 5$World]
        return "".join(encoded) #5$Hello5$World
    def decode(self, s: str) -> List[str]:
        result = []
        count = ""
        i=0
        while i < len(s):
            if s[i].isdigit():
                count += s[i]
                i += 1
            elif s[i] == '$':
                string = s[i+1:i+int(count)+1]
                i += int(count)+1
                count = ""
                result.append(string)
        return result