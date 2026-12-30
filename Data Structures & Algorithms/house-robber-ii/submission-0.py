class Solution:
    def rob(self, nums: List[int]) -> int:
        def rob_line(lo:int,hi:int)->int:
            prev1,prev2 =0,0
            for i in range(lo,hi+1):
                prev1,prev2= max(prev1,prev2+nums[i]),prev1
            return prev1
        n= len(nums)
        if n==1:
            return nums[0]
        return max(rob_line(0,n-2), rob_line(1,n-1))