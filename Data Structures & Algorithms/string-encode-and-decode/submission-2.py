class Solution:
    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for string in strs: #[Hello,World]
            encoded_string += f"{len(string)}$"
            encoded_string += string
        return encoded_string #5$Hello5$World
    def decode(self, s: str) -> List[str]:
        result = []
        string = ""
        count = ""
        i=0
        while i < len(s):
            if s[i].isdigit():
                count += s[i]
                i += 1
            elif s[i] == '$' and s[i-1].isdigit():
                string = s[i+1:i+int(count)+1]
                i += int(count)+1
                count = ""
                result.append(string)
        return result