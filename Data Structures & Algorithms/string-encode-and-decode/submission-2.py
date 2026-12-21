class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) == 0:
            return "" 
        else:
            return '\1e' + '\1e'.join(strs)

    def decode(self, s: str) -> List[str]:
        if len(s) == 0:
            return []
        assert s[0:2] == '\1e'
        return s[2:].split('\1e')
