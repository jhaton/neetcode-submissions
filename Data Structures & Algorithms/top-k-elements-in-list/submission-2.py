class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts: Dict[int, int] = {}
        for n in nums:
            if n in counts:
                counts[n] += 1
            else:
                counts[n] = 1
        top = []
        while k != 0:
            m = max(counts, key=counts.get)
            top.append(m)
            counts.pop(m)
            k -= 1
        return top
