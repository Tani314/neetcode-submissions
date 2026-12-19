class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums = sorted(nums)
        result,path =[],[]
        def backtrack(start,remaining):
            if remaining == 0:
                result.append(path[:])
                return
            for i in range(start,len(nums)):
                n = nums[i]
                if n>remaining:
                    break
                path.append(n)
                backtrack(i,remaining-n)
                path.pop()


        backtrack(0,target)
        return result