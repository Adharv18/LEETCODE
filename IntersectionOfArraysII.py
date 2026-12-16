from collections import Counter
class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        arr = []
        countnum1 = Counter(nums1)
        countnum2 = Counter(nums2)
        for i in countnum1:
            if i in countnum2:
                for _ in range(min(countnum1[i],countnum2[i])):
                    arr.append(i)
        return arr
