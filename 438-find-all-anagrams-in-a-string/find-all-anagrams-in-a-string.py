
class Solution(object):
    def findAnagrams(self, s, p):
        """
        :type s: str
        :type p: str
        :rtype: List[int]
        """
        if len(p) > len(s): # if p is longer than s, then no anagram is possible
            return []
        
        def update(count, ch, value): # fnc to update char count
            if ch in count:
                count[ch] += value # incr or decr count
            else:
                count[ch] = value # add new char

            if count[ch] == 0:
                del count[ch] # remove char if its count becomes zero

        s_count = {}
        p_count = {}
        ans = []
        left = 0

        for ch in p:
            update(p_count, ch, 1) #store freq of each char in p

        for right in range(len(s)):
            update(s_count, s[right], 1) # add current char to window

            if right - left + 1 > len(p): #check if window size exceeds len(p)
                update(s_count, s[left], -1) #remove leftmost char from window
                left += 1

            if s_count == p_count: # check if current window is an anagram
                ans.append(left) # store starting index of anagram

        return ans