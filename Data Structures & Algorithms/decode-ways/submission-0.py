class Solution:
    def numDecodings(self, s: str) -> int:
        next1,next2 = 1,0
        for i in range(len(s)-1,-1,-1):
            if s[i] == '0':
                current=0
            else:
                current = next1
                two_digit_ok= i+1<len(s) and (s[i]=='1' or (s[i]=='2' and s[i+1]<= '6'))
                if two_digit_ok:
                    current +=next2
            next1,next2 = current, next1
        return next1