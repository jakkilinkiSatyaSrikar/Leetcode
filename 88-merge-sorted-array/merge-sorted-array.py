class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        k = m
        if m!=0:
            if n==0:
                return nums1
            else:
                j = 0
                while k<len(nums1) and j<len(nums2):
                    nums1[k] = nums2[j]
                    j+=1
                    k+=1
                print(nums1)
                nums1.sort()
                return nums1
        else:
            if len(nums1)==0:
                nums1 = nums2
                return nums1
            else:
                j = 0
                i = 0
                while j<len(nums2) and i<len(nums1):
                    nums1[i] = nums2[j]
                    j+=1
                    i+=1
                if j<len(nums2):
                    while j<len(nums2):
                        nums1.append(nums2[j])
                        j+=1
                print(nums1)
            return nums1