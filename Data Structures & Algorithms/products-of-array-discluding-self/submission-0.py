class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        mul = 1
        zero_count = 0
        result = []
        for num in nums:
            if num != 0:
                mul = mul*num
            else:
                zero_count += 1
        
        for num in nums:
            if num != 0 and zero_count > 0:
                result.append(0)
            elif num != 0 and zero_count == 0:
                result.append(int(mul/num))
            elif num == 0 and zero_count > 1:
                result.append(0)
            else:
                result.append(mul)
        
        return result
