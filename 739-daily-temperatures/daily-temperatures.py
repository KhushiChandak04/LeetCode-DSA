class Solution(object):
    def dailyTemperatures(self, temperatures):
        """
        :type temperatures: List[int]
        :rtype: List[int]
        """
        n = len(temperatures)
        ans = [0]*n #initilise a dp array here
        stack = [] #use monotonic stack concept here, if curr temp is greater than top stack, pop that indec, continue until no longer warmer temp at the stack top

        for i in range(n):

            while stack and temperatures[i] > temperatures[stack[-1]]: #compare to stack top
                prev = stack.pop()
                ans[prev] = i-prev #curr day is i, prev day is prev, we need diff of temps

            stack.append(i) #store curr day's index
        
        return ans