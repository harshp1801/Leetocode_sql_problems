class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        p1 = 0
        p2 = len(numbers)-1
        while p1<p2:
            numsum = numbers[p1]+numbers[p2]
            if numsum < target:
                p1+=1
            elif numsum > target:
                p2-=1
            else:
                return [p1+1, p2+1]

        