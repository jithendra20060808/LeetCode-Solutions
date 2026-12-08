class Solution:
    def thirdMax(self, nums: list[int]) -> int:
       s = set(nums)
       l = list(s)
       l.sort()
       if len(l)<3:
        return l[-1]
       else:
        return l[-3]

            


        