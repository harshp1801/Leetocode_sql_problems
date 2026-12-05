class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        curr_cnt = 1
        candidate = nums[0]
        for i in range(1,len(nums)):
            if nums[i] == candidate:
                curr_cnt+=1
            elif curr_cnt == 0:
                candidate = nums[i]
                curr_cnt = 1
            else:
                curr_cnt-=1
        return candidate
        