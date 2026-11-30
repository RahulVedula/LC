class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.shoppers = 0
        self.n = n
        self.discount = discount
        self.product_price = {products[i] : prices[i] for i in range(len(products))}

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.shoppers += 1
        total = 0
        for i, product in enumerate(product):
            price = self.product_price[product]
            total += price * amount[i]
        return total if self.shoppers % self.n != 0 else total * ((100-self.discount)/100)
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)