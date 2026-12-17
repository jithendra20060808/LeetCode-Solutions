class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        stack = []
        l = []
        d = {}

        for i in range(2 * len(nums)):
            x = nums[i % len(nums)]

            while len(stack) != 0 and x > nums[stack[-1]]:
                d[stack[-1]] = x
                stack.pop()

            if i < len(nums):
                stack.append(i)

        for i in range(len(nums)):
            l.append(d.get(i, -1))

        return l