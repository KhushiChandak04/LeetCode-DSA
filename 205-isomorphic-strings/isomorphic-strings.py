class Solution(object):
    def isIsomorphic(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        d1 = {} #stores s to t mapping
        d2 = {} #stores t to s mapping

        for i in range(len(s)):
            a = s[i]
            b = t[i] #traverse both strings

            if a in d1 and d1[a] !=b: #chk if a is alrd mapped to a diff char
                return False

            if b in d2 and d2[b] !=a: #chk if b is alrd mapped to a diff char
                return False

            d1[a] = b
            d2[b] = a #store mappings in both dirn

        return True #if all valid