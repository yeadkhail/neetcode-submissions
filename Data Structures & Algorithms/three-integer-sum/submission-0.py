class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = set()
        result = []
        nums.sort()
        print(nums)



        for i,num in enumerate(nums):
            l = i+1
            r = len(nums)-1
            while l < r:
                if l == i:
                    l+=1
                elif r == i:
                    r-=1
                else:
                    if nums[l] + nums[r] + num > 0:
                        r-=1
                    elif nums[l] + nums[r] + num < 0:
                        l+= 1
                    else:
                        res.add((num, nums[l], nums[r])) 
                        l+=1

                
                    

    
        return [list(t) for t in res]


        