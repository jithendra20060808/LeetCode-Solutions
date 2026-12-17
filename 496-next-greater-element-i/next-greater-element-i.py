class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        l = []

        for i in nums1:
            x = nums2.index(i)
            ans = -1

            for j in range(x+1, len(nums2)):
                if nums2[j] > i:
                    ans = nums2[j]
                    break

            l.append(ans)

        return l