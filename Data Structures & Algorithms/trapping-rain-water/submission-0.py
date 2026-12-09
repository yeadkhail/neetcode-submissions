class Solution:
    def trap(self, height: List[int]) -> int:

        if not height:
            return 0

        lp = 0
        rp = len(height) -1
        lmax = height[lp]
        rmax = height[rp]

        sum = 0

        while lp < rp:
            if lmax < rmax :
                lp = lp + 1
                lmax = max(lmax,height[lp])
                sum += max(0,lmax-height[lp])
            else:
                rp = rp -1
                rmax = max(rmax, height[rp])
                sum += max(0,rmax - height[rp])

        return sum
        