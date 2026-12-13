class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        i = 0
        j = k-1
        summ = sum(nums[i:j+1])
        bestSumm = summ
        while j < len(nums)-1:
            summ -= nums[i]
            i += 1
            j += 1
            summ += nums[j]
            bestSumm = max(bestSumm,summ)
        return bestSumm/k
