class Solution:
    def rob(self, nums: List[int]) -> int:
        prev1,prev2 = 0,0
        for money in nums:
            prev1 , prev2 = max(prev1,prev2+money), prev1
        return prev1