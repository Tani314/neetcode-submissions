class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        best=cur_max=cur_min=nums[0]
        for x in nums[1:]:
            candidates= (x, x*cur_min, x*cur_max)
            cur_max, cur_min = max(candidates), min(candidates)
            best= max(cur_max,best)
        return best