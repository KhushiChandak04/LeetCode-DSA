
class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        total = sum(nums)

        left_sum = 0
        min_diff = float('inf')
        ans = 0

        for i in range(n):

            left_sum += nums[i]
            left_avg = left_sum // (i + 1)

            right_sum = total - left_sum # calculate right sum

            if i == n - 1:
                right_avg = 0 #no elements on right side
            else:
                right_avg = right_sum // (n - i - 1) #calculate right average

            diff = abs(left_avg - right_avg) #calculate average difference

            if diff < min_diff: #check if current diff is minimum
                min_diff = diff
                ans = i

        return ans