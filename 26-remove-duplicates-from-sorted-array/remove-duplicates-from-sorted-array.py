class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        c = []
        x = nums[::]
       
        for i in range (len(x)):
            if x[i] not in c:
                c.append(x[i])
            else:
                nums.remove(x[i])
        print(len(nums))
        