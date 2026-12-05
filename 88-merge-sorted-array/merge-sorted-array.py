class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        pointer1 = m-1
        pointer2 = n-1
        pointer3 = m+n-1
        if m == 0:
            while pointer2>=0:
                nums1[pointer3] = nums2[pointer2]
                pointer3-=1
                pointer2-=1
            return nums1
        if n == 0:
            return nums1
        i = 0
        while pointer2>=0:
            if pointer1>=0:
                if nums2[pointer2]>nums1[pointer1]:
                    nums1[pointer3] = nums2[pointer2]
                    pointer2-=1
                    pointer3-=1
                elif nums2[pointer2]<=nums1[pointer1]:
                    nums1[pointer1],nums1[pointer3] = nums1[pointer3],nums1[pointer1]
                    pointer3-=1
                    pointer1-=1
            else:
                nums1[pointer3] = nums2[pointer2]
                pointer2-=1
                pointer3-=1
        return nums1            
