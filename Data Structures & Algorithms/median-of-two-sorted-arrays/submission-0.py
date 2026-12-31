class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1      # we binary search on nums1, run time O(min(log n, log m))

        n, m = len(nums1), len(nums2)     # We hate the question and we want n to be smaller than m. 
        lo, hi = 0, n       # We are binary searching on the size of the left partition. It can range from lo to hi

        while lo <= hi:
            mid = (lo + hi) // 2        #mid: number of items from nums1
            p = (m + n + 1) // 2  - mid      #p: number of items from nums2

            l1 = nums1[mid - 1] if mid > 0 else float("-inf")
            r1 = nums1[mid] if mid < n else float("inf")
            l2 = nums2[p - 1] if p > 0 else float("-inf")
            r2 = nums2[p] if p < m else float("inf")

            if r2 < l1:         # We took too much from nums1
                hi = mid - 1
            elif r1 < l2:       # We took too little from nums1
                lo = mid + 1
            else:
                even = (m + n) % 2 == 0
                median = (max(l1,l2)+min(r1,r2))/2 if even else max(l1,l2)
                return median

            
        print("Something went wrong")
            