class Solution:
    def isHappy(self, n: int) -> bool:
        dct_num = {}
        sum_ = 0
        curr_num = n
        while True:
            rem = n%10
            sum_ += rem**2
            n = n//10
            if n == 0:
                if sum_==1:
                    return True
                if sum_ in dct_num:
                    return False
                dct_num[curr_num] = sum_
                curr_num = sum_
                n = sum_
                sum_ = 0
