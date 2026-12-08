class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxx = nums[0]
        minn = nums[0]
        result = nums[0]

        for i in range(1, len(nums)):
            x = nums[i]

            if x < 0:
                maxx, minn = minn, maxx

            maxx = max(x, maxx * x)
            minn = min(x, minn * x)

            result = max(result, maxx)

        return result