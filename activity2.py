class Computer():
    def __init__(self):
        self.__maxprice=900
    def sell(self):
        print("The maxprice is:", self.__maxprice)
    def setsellingprice(self,price):
        self.__maxprice = price
c = Computer()
c.sell()
c.__maxprice = 1000
c.sell()
c.setsellingprice(1000)
c.sell()