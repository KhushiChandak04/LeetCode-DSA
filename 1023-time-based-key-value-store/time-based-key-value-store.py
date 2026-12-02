class TimeMap(object):

    def __init__(self):
        self.store = {} #create a dict, timestamp : val pair

    def set(self, key, value, timestamp):
        """
        :type key: str
        :type value: str
        :type timestamp: int
        :rtype: None
        """
        if key not in self.store:
            self.store[key] = [] #create a new key if does not exist
        self.store[key].append((timestamp, value)) #append values corresp to keys

    def get(self, key, timestamp):
        """
        :type key: str
        :type timestamp: int
        :rtype: str
        """
        if key not in self.store:
            return "" #bklank return

        values = self.store[key] #all keys ka total

        left = 0 #use binary search to find corresp
        right = len(values)-1
        ans = ""

        while left <= right:
            mid = (left+right) // 2

            if values[mid][0] <= timestamp:
                ans = values[mid][1] #store its corresponding val
                left = mid+1
            else:
                right = mid-1
                
        return ans

# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)