class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        d = []
        e = []
        summ = 0
        for i in nums:
            summ+=i
            d.append(summ)
        gumm = 0
        for i in nums[::-1]:
            gumm+=i
            e.insert(0,gumm)
        for i in range(len(nums)):
            if d[i] == e[i]:
                return i
        else:
            return -1
    
        