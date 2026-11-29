
class Solution(object):
    def partitionLabels(self, s):
        """
        :type s: str
        :rtype: List[int]
        """

        last = {}

        for i in range(len(s)): #store last occurrence of each char
            last[s[i]] = i

        ans = []
        start = 0
        end = 0

        for i in range(len(s)):

            end = max(end, last[s[i]])

            if i == end: #partition is complete
                length = end - start + 1
                ans.append(length)
                start = i + 1

        return ans