class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        a : int = 0

        for num in nums:
            a = a ^ num
        
        return a
        