class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1
        mini = nums[0]

        while l <= r:
            # If the current window is already sorted, nums[l] is its minimum
            if nums[l] < nums[r]:
                mini = min(mini, nums[l])  # Fixed variable update
                break

            mid = (l + r) // 2
            mini = min(mini, nums[mid])

            # Left side is sorted, so minimum must be in the right unsorted side
            if nums[mid] >= nums[l]:  # Fixed condition (>= instead of >)
                l = mid + 1
            else:
                r = mid - 1

        return mini