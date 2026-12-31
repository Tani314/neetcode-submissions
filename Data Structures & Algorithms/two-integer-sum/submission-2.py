class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        index_of= {}
        for i,num in enumerate(nums):
            compliment = target-num
            if compliment in index_of:
                return [index_of[compliment], i]
            index_of[num] = i
        return []