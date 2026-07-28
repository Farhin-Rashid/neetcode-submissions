class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        for word in strs:
            encoded_str += f"{len(word)}" + "#" + word 
        return encoded_str

    def decode(self, s: str) -> List[str]:
        decoded_s = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            w = int(s[i:j])
            i = j + 1
            j = i + w
            decoded_s.append(s[i:j])
            i = j


        return decoded_s
