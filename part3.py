class computer:
    def __init__(self):
       self.__maxprice = 900
    def sell(self):
        print(f"Selling price is {self.__maxprice}")
    def setmaxprice(self,price):
        self.__maxprice = price
c = computer()
c.__maxprice = 1000
c.sell()
name="chetan"
print(name[::-1]) # to reverse