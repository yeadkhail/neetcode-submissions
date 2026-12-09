class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = [0 for _ in range(len(nums))]
        prefix = 1
        postfix = 1

        for i,num in enumerate(nums):
            result[i] = prefix
            prefix = prefix*num
            print(num,result,prefix)
        
        for i,num in enumerate(reversed(nums)):
            result[len(nums) - i - 1] = result[len(nums) - i -1] * postfix
            postfix = postfix * num
            print(num,result,postfix)

        return result 
