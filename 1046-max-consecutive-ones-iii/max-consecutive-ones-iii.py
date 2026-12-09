class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left = 0
        c = 0
        mc = 0
        for right in range(len(nums)):
            if nums[right] == 0:
                c+=1
            while c > k:
                if nums[left] == 0:
                    c-=1
                left+=1
            l = right - left+1
            mc= max(mc,l)
        return mc




        