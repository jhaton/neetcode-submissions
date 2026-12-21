class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_count = {}
        t_count = {}
        for rune in s:
            if rune not in s_count:
                s_count[rune] = 1
            else:
                s_count[rune] += 1
        for rune in t:
            if rune not in t_count:
                t_count[rune] = 1
            else:
                t_count[rune] += 1
        return s_count == t_count
        