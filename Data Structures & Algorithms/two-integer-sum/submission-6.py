class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
#attempting hash map
        mapTracking = {}

        for i, n in enumerate(nums):
            #i is the index, n is the value in nums at index i
            if target-n in mapTracking:
                return [mapTracking[target-n], i]
            mapTracking[n] = i