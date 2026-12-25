class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # if length of s is 0 return 0

        # store a max variable as 1
        # create a set to store all seen chars
        # i and j 0, 1
        # while j hasnt reached the end of the set
            # while j char is in the set
                # remove the char in i from the set
                # add 1 to i
            # update our max as max(max, j - i + 1)

            # add the char in j to the set
            # add 1 to j
            


        if len(s) == 0:
            return 0
        
        longest = 1
        seen = set()
        seen.add(s[0])
        i, j = 0, 1

        while j < len(s):
            while s[j] in seen:
                seen.remove(s[i])
                i += 1
            longest = max(longest, j - i + 1)

            seen.add(s[j])
            j += 1
        
        return longest
