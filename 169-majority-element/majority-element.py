class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        x = len(nums)//2
        d = {}
        for i in nums:
            if i not in d:
                d[i] = 1
            else:
                d[i]+=1
        for key,value in d.items():
            if value > x:
                return key
        