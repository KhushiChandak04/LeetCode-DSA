class Cashier(object):

    def __init__(self, n, discount, products, prices):
        """
        :type n: int
        :type discount: int
        :type products: List[int]
        :type prices: List[int]
        """
        self.n=n
        self.discount=discount
        self.count=0

        self.price = {} #store product id and price in a dictionary

        for i in range(len(products)):
            self.price[products[i]] = prices[i]

    def getBill(self, product, amount):
        """
        :type product: List[int]
        :type amount: List[int]
        :rtype: float
        """
        self.count += 1

        bill = 0

        for i in range(len(product)): #calculate original bill
            bill += self.price[product[i]] * amount[i]

        if self.count % self.n == 0:  #apply discount to every nth customer
            bill = bill*(100-self.discount) / 100.0

        return bill


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)