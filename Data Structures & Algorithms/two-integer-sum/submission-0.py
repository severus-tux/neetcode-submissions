class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        D: dict[int, int]  = {}
        n: int = len(nums)

        for i, x in enumerate(nums):
            if target - x in D:
                return [D[target-x],i]
            D[x] = i