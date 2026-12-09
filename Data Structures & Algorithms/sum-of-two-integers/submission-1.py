class Solution:
    def getSum(self, a: int, b: int) -> int:
        
        res = 0
        mask = 0xFFFFFFFF
        max_int = 0x7FFFFFFF
        a1 = a & mask
        b1 = b & mask

        while b1:
            res = (a1 ^ b1) & mask
            temp = (a1 ^ b1) & mask
            temp2 = ((a1 & b1) << 1) & mask
            a1 = temp 
            b1 = temp2 

        return a1 if a1 <= max_int else ~(a1^mask)
        