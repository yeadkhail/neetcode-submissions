class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        longest = 0
        for num in nums:
            if num-1 not in s:
                length = 0
                i = 0
                while num + i in s:
                    length+= 1
                    i+= 1
                    longest = max(longest,length)
        return longest
        
        