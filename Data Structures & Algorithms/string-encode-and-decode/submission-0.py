class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for string in strs:
            for char in string:
                encoded_char = chr(ord(char)+1)
                encoded_string += encoded_char
            # to mark the end of a string, use delimeter
            encoded_string += "$"
        return encoded_string

    def decode(self, s: str) -> List[str]:
        result = []
        string = ""
        for encoded_char in s:
            if encoded_char != "$":
                char = chr(ord(encoded_char)-1)
                string += char
            else:
                result.append(string)
                string = "" 
        return result