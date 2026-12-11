class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = []
        suffix = []
        result = []
        x = 1
        for i in nums:
            x*=i
            prefix.append(x)
        y = 1
        for i in nums[::-1]:
            y*=i
            suffix.insert(0,y)
        for i in range(len(nums)):
            if i == 0:
                result.insert(i,suffix[i+1])
            elif i == len(nums)-1:
                result.insert(i,prefix[i-1])
            else:
                result.insert(i,suffix[i+1]*prefix[i-1])
        return result



        
        
        