class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ''
        for i in strs:
            i += "➕"
            s += i
        return s

    def decode(self, s: str) -> List[str]:

        res = []
        s = s.split("➕")
        s.pop()
        return s
