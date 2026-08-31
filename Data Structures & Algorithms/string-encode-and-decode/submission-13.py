class Solution:

    def encode(self, strs: List[str]) -> str:
        encode = ""
        for item in strs:
            build_word = f"{len(item)}#{item}"
            encode = encode + build_word
        print(encode)
        return encode


    def decode(self, s: str) -> List[str]:
        decode = []
        
        start = 0

        while start < len(s):
            end = start
            while s[end] != "#":
                end += 1
            length = int(s[start:end])
            start = end + 1
            end = start + length
            tmp = s[start:end]
            print(tmp)
            decode.append(tmp)
            start = end
        return decode



