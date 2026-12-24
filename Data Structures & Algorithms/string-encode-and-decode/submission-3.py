class Solution:

    def encode(self, strs: List[str]) -> str:
        # new empty string
        # for every string
            # check how much chars it is
            # add that as a char
            # add original string
        # return output

        output = ""
        for s in strs:
            output += chr(len(s)) + s
        
        return output
    def decode(self, s: str) -> List[str]:
        # new empty list output
        # take our big string
        # while we havnt reached the end of the string
            # read the first character convert it to an int with ord
            # read the next characters according to that int and append to output
        #return our output list

        output = []
        i = 0
        while i < len(s):
            amount = ord(s[i])
            print(ord(s[i]))

            string = s[i + 1:i + amount + 1]
            output.append(string)
            i += amount + 1
        
        return output