class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        total = sum(nums)

        curr_sum = 0
        max_sum = nums[0]

        curr_min = 0
        min_sum = nums[0]

        for i in range(len(nums)):
            curr_sum = max(curr_sum + nums[i], nums[i])
            max_sum = max(max_sum, curr_sum)

            curr_min = min(curr_min + nums[i], nums[i])
            min_sum = min(min_sum, curr_min)

        if max_sum < 0:
            return max_sum

        return max(max_sum, total - min_sum)