class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        lo = mid = 0
        hi = len(nums) - 1
        below = True
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] > target:
                hi = mid - 1
                below = True
            elif nums[mid] < target:
                lo = mid + 1
                below = False
            else:
                return mid

        return mid if below else mid + 1
