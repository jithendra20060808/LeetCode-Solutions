class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        d = []
        count = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                count+=1    
            else:
                d.append(count)
                count = 0
            d.append(count)
        return max(d)


        