class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums)-1
        mini = min(nums)
        while l<=r:
            if nums[l] < nums[r]:
                res = min(mini,nums[l])
                break
            mid = (l+r)//2
            if nums[mid] < nums[r]:
                r = mid-1
            else:
                l = mid+1
              
        return mini