class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        d ={}
        f = []
        for i in nums:
            if i not in d:
                d[i] = 1
        for i in nums:
            if d[i] <=2:
                f.append(i)
                d[i]+=1
        nums[:] = f[::]
        return len(f)


        