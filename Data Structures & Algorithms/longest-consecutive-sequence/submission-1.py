class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest= 0
        n = len(nums)
        num_set = set(nums)

        for start in num_set:
            if start -1 not in num_set:
                length =1
                while start+length in num_set:
                    length += 1
                longest= max(length, longest)
        return longest