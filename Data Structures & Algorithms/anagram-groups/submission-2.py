class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # make a dictionary
        # for every string
            # make a freq list
            # for every character in the string
                # add +1 to char to our freq list
            # check if our freq list is in our dictionary
                # if it is then add this to the dictionarys values list
            # else add our freq list to the dictionary as a tuple
        
        # create a string that has all the values of our dictionary as sublists whatever and then return

        dic = {}
        for s in strs:
            freq = [0] * 26
            for c in s:
                indx = ord(c) - ord('a')
                freq[indx] += 1
            tup = tuple(freq)
            if tup in dic:
                dic[tup].append(s)
            else:
                dic[tup] = [s]
        
        output = []
        for l in dic.values():
            output.append(l)
        
        return output