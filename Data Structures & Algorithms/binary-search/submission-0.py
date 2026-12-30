class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if not nums:
            return -1

        lo = 0
        high = len(nums) - 1

        while lo <= high:
            mid = (lo + high) // 2

            if nums[mid] > target:
                high = mid - 1
            elif nums[mid] < target:
                lo = mid + 1
            else:
                return mid
        return -1