class Solution(object):
    def merge(self, nums1, m, nums2, n):

        nums1[:] = nums1[:m]
        # nums1 = nums1[:m]  # This creates a new list and does not modify the original nums1
        nums1.extend(nums2)
        nums1.sort()