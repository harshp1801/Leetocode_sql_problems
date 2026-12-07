class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        dct = {}
        for i in range (len(numbers)):
            num = numbers[i]
            diff = target - num
            if num in dct:
                return [dct[num],i+1]
            else:
                dct[diff] = i+1



        