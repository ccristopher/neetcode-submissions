class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # for each number in nums
            # make a prefix sum
        
        # for each number in nums but backwards
            #make a suffix sum?
        
        #and then for each number in nums
            # replaced that number with the prefix times the suffix
        
        #return!

        pref = [1] * (len(nums) + 1)
        for i in range(len(nums)):
            pref[i + 1] = pref[i] * nums[i]
        
        pref = pref[:-1]

        suf = [1] * (len(nums) + 1)
        for i in range(len(nums)):
            suf[-i - 2] = suf[-i - 1] * nums[-i - 1]
        
        suf = suf[1:]

        output = []
        for i in range(len(nums)):
            output.append(pref[i] * suf[i])
        return output