class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        dct = {}
        for i in range(len(nums)):
            diff = target - nums[i]
            if nums[i] in dct:
                return [dct[nums[i]], i]
            else:
                dct[diff] = i
        