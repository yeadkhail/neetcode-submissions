class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxsum = nums[0]
        currsum = nums[0]
        for num in  nums[1:]:
            currsum = max(num,currsum+num)
            maxsum = max(maxsum,currsum)

        return maxsum
        