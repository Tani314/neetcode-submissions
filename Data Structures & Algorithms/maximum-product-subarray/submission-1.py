class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        best=cur_min=cur_max=nums[0]
        for num in nums[1:]:
            candidates= (num, num*cur_min, num*cur_max)
            cur_min,cur_max= min(candidates), max(candidates)
            best=max(best,cur_max)
        return best