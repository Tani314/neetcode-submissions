class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        largest_sum = current = nums[0]
        for x in nums[1:]:
            current = max(x, current+x)
            largest_sum = max(largest_sum, current)
        
        return largest_sum
