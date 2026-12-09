class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        l = [[] for _ in range(len(nums  )+1)]
        result = []
        for num in nums:
            if num not in d:
                d[num] = 0
            else:
                d[num]+= 1
        for key in d:
            l[d[key]].append(key)
        for i in range(1,len(nums)+2):
            for num in l[-i]:
                result.append(num)
                if len(result) == k:
                    return result
                
