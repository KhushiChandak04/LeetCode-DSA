class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        first = 0
        second = 0

        #find the two largest absolute values
        for num in nums:
            num = abs(num)

            if num >= first:
                second = first # update second largest
                first = num # update largest
            elif num > second:
                second = num # update second largest

        # multiply both values with the maximum replacement
        return first * second * 100000