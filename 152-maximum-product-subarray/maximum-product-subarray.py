class Solution(object):
    def maxProduct(self, nums):
        n=len(nums)
        maxi=nums[0]
        mini=nums[0]
        result=nums[0]
        
        for i in range(1,n):
            num=nums[i]
            
            temp=max(num,maxi*num,mini*num)
            mini=min(num,mini*num,maxi*num)
            maxi=temp
            if maxi>result:
                result=maxi
        return result