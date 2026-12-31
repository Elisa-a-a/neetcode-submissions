class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        previousMap = {}
        for i, n in enumerate(nums):
            value = target-n
            if value in previousMap:
                return [previousMap[value], i]
            else:
                previousMap[n]=i