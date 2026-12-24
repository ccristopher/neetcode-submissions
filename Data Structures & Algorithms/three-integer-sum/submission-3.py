class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # output

        #sort list
        # for each number
            # find its complement make it k
            # cut the next series of numbers
            # in the cut find all the two sums:
                # turn the cut into a set
                # so for each item in our cut
                # find its complement with our k
                # check if that complement is in our cut
                    # if it is append to our output
            # add 1 until its not the same number
        # return output

        output = []

        nums.sort()

        i = 0
        while i < len(nums):
            if i > 0 and nums[i] == nums[i - 1]:
                i += 1
                continue

            k = -nums[i]

            hashs = nums[i+1:]

            j = 0
            while j < len(hashs):
                if j > 0 and hashs[j] == hashs[j - 1]:
                    j += 1
                    continue

                complement = k - hashs[j]
                if complement in nums[i+2+j:]:
                    output.append([complement, hashs[j], -k])
                
                j += 1
            
            i += 1
        
        return output