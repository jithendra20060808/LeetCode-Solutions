class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        d = []
        count=0
        summ = sum(arr[:k])
        avg = summ/k
        for i in range(k,len(arr)):
            summ+=arr[i]
            summ-=arr[i-k]
            d.append(summ/k)
        d.append(avg)
        for i in d:
            if i >= threshold:
                count+=1
        return count


            
        