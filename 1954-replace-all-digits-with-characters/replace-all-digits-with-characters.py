class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        s = list(s) #convert string to list

        for i in range(1, len(s), 2): #traverse odd indices
            shift = int(s[i]) #get the digit
            s[i] = chr(ord(s[i-1]) + shift) #shift previous char

        return ''.join(s) #convert list back to string