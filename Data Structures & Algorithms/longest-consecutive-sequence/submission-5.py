class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # create a set from nums
        # create a max var
        # for each number in nums
        # if prev number is in the set
        # then go to next number
        # if prev number is not in set
        # count up and update max var if necessary

        hashset = set(nums)
        maxv = 0

        for num in hashset:
            cur = 1
            if num - 1 in hashset:
                continue
            temp = num
            while temp + 1 in hashset:
                temp += 1
                cur += 1
            
            maxv = max(maxv, cur)
        
        return maxv