class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        count = 0
        curr_max = 0
        for num in nums:
            if num == 1:
                count += 1
                curr_max = max(count, curr_max)
            else:
                count = 0
        return curr_max