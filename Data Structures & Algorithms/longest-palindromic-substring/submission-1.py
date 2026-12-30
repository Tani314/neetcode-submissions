class Solution:
    def longestPalindrome(self, s: str) -> str:
        def expand(left:int,right:int)->tuple[int,int]:
            while left>=0 and right<len(s) and s[left]==s[right]:
                left-=1
                right+=1
            return (left+1,right)
        best_start, best_end = 0,0
        for center in range(len(s)):
            for lo,hi in ((center,center),(center,center+1)):
                start,end= expand(lo,hi)
                if end-start> best_end-best_start:
                    best_start,best_end= start,end
        
        return s[best_start:best_end]
