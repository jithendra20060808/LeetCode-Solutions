class Solution:
 def findMaxAverage(self, nums: List[int], k: int) -> float:
    summ = sum(nums[0:k])
    maxx = summ
    for i in range(k,len(nums)):
          summ+=nums[i]
          summ-=nums[i-k]
          maxx=max(maxx,summ)
    return maxx/k
    
       


        