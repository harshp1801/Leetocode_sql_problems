class Solution:
    def maxArea(self, height: list[int]) -> int:
        pl = 0
        pr = len(height)-1
        curr_trap = max_trap = 0
        while pl<pr:
            min_num = min(height[pl], height[pr])
            width = pr-pl
            curr_trap = min_num * width
            if height[pl]>height[pr]:
                pr-=1
            elif height[pl]<=height[pr]:
                pl+=1
            max_trap = max(max_trap, curr_trap)
        return max_trap


        