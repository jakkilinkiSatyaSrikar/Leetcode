class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        expected = []
        for i in nums:
            if len(expected)==0 or i not in expected:
                expected.append(i)
        k = len(expected)
        for i in range(0,k):
            nums[i] = expected[i]
        return k