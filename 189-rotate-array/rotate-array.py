class Solution:
    def reversal(self,nums,p1,p2):
        while p1<p2:
            nums[p1],nums[p2] = nums[p2],nums[p1]
            p1+=1
            p2-=1
        return nums


    def rotate(self, nums: list[int], k: int) -> None:
        n = len(nums)
        if n == 0 or k == 0:
            return nums
        k = k%n
        p1 = 0
        p2 = n-1
        nums = self.reversal(nums,p1,p2)
        p1 = 0
        p2 = k-1
        nums = self.reversal(nums,p1,p2)
        p1 = k
        p2 = n-1
        nums = self.reversal(nums,p1,p2)
        return nums




        