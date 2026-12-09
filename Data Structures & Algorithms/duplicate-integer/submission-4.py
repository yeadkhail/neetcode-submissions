class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        set_num = set()
        for num in nums:
            if num  not in set_num:
                set_num.add(num)
            else:
                return True
        return False

        