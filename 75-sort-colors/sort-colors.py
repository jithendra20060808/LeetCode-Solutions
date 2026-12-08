class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        for i in nums:
            if i == 2:
                nums.remove(i)
                nums.append(i)
        nums[:] = nums[::-1]
        for i in nums:
            if i == 0:
                nums.remove(i)
                nums.append(i)
        nums[:] = nums[::-1]
        

        