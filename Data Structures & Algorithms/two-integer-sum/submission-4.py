class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        hset = {}
        for i in range(len(nums)):
            if target - nums[i] in hset:
                return [hset[target - nums[i]], i]
            hset[nums[i]] = i