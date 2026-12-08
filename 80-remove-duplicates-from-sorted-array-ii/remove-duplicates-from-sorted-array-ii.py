class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 2:
            return n #each element can appear atmost 2 times

        i=2

        for j in range(2,n):
            if nums[j] != nums[i-2]: #chk if curr element can be included
                nums[i]=nums[j] #place valid element at i
                i+= 1
                
        return i