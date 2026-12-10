class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        position = {} #store index of each number

        for i in range(len(nums)):

            position[nums[i]] =i #store index of each number

        for old,new in operations:
            idx = position[old] #find index of old number
            nums[idx] = new #replace old with new
            del position[old] #remove old number
            position[new] = idx #update new nos indx

        return nums