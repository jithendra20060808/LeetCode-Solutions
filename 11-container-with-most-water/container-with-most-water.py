class Solution:
    def maxArea(self, height: list[int]) -> int:
        maxx = 0
        i = 0
        j = len(height)-1
        while i < j:
         w = j-i
         minn = min(height[i],height[j])
         a = w*minn
         maxx= max(maxx,a)
         if height[i]<height[j]:
            i+=1
         else:
            j -=1
        return maxx
        
        