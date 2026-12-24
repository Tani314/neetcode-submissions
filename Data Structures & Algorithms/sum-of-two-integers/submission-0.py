class Solution:
    def getSum(self, a: int, b: int) -> int:
        MASK = 0XFFFFFFFF
        MAX_INT= 0X7FFFFFFF
        a &= MASK
        b &= MASK
        while b:
            carry= ((a&b)<<1) & MASK
            a= a^b
            b= carry
        return a if a<=MAX_INT else ~(a^MASK)