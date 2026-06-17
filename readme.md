# Merge Sorted Array (LeetCode 88)

## Problem

You are given two integer arrays `nums1` and `nums2`, sorted in
non-decreasing order, and two integers `m` and `n`.

Merge `nums2` into `nums1` as one sorted array.

The final sorted array should be stored inside `nums1`.

`nums1` has a length of `m + n`, where: - The first `m` elements are the
actual values. - The last `n` elements are placeholders (`0`) and should
be ignored while merging.

### Example

**Input**

``` text
nums1 = [1,2,3,0,0,0]
m = 3
nums2 = [2,5,6]
n = 3
```

**Output**

``` text
[1,2,2,3,5,6]
```

------------------------------------------------------------------------

## My Solution (Simple Approach)

``` python
class Solution(object):
    def merge(self, nums1, m, nums2, n):
        nums1[:] = nums1[:m]
        nums1.extend(nums2)
        nums1.sort()
```

### Explanation

1.  Keep only the first `m` elements in `nums1`.
2.  Append all values from `nums2`.
3.  Sort the final array.

### Complexity

-   Time Complexity: O((m+n) log(m+n))
-   Space Complexity: O(1) extra space (modifies `nums1` directly)
