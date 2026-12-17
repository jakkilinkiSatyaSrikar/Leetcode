class Solution:
    def canBeIncreasing(self, nums: list[int]) -> bool:
        i = 0
        chance = 0
        while i<len(nums):
            if i!=len(nums)-1:
                if nums[i]>=nums[i+1]:
                    if chance == 0:
                        if i+2 <= len(nums)-1:
                            if nums[i] >= nums[i+2]:
                                nums.pop(i)
                            else:
                                nums.pop(i+1)
                        else:
                            nums.pop(i+1)
                        if i!=0:
                            i-=2
                        else:
                            i-=1
                        chance = 1
                    else:
                        return False
            i=i+1
        return True