class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams: Dict[str, List[str]] = {}
        for s in strs:
            skey = ''.join(sorted(s))
            if skey in anagrams:
                anagrams[skey].append(s)
            else:
                anagrams[skey] = [s]
        return anagrams.values()