class Solution(object):
    def nthUglyNumber(self, n, a, b, c):
        """
        :type n: int
        :type a: int
        :type b: int
        :type c: int
        :rtype: int
        """
        def gcd(x, y):
            while y != 0:
                temp = y
                y = x % y
                x = temp
            return x
        
        def lcm(x, y):
            return (x * y)//gcd(x, y) #lcm is basically product of num / gcd

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        #count ugly numbers up to x
        def count(x):
            total = x//a + x//b + x//c

            total -= x//ab
            total -= x//bc
            total -= x//ac

            total += x//abc

            return total

        left = 1
        right = 2 * 10**9 #given upper limit in constrsints as we cannot use inf here

        while left < right: #binary search here
            mid = (left + right) // 2

            if count(mid) < n:
                left = mid + 1
            else:
                right = mid

        return left
