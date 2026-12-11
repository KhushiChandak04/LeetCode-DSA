class Solution(object):
    def wordPattern(self, pattern, s):
        """
        :type pattern: str
        :type s: str
        :rtype: bool
        """
        words = s.split()

        if len(pattern) != len(words):
            return False

        char_to_word = {} #initiate empty lists here
        word_to_char = {}

        for i in range(len(pattern)):
            ch = pattern[i]
            word = words[i]

            if ch in char_to_word:
                if char_to_word[ch] != word:
                    return False

            if word in word_to_char:
                if word_to_char[word] != ch:
                    return False

            char_to_word[ch] = word
            word_to_char[word] = ch

        return True