class Computer:

    def __init__(self):
        self.__maxprice=900

    def sell(self):
        print("Sellling price:{}".format(self.__maxprice))

    def setMaxPrice(self,price):
        self.__maxprice=price


c=Computer()
c.sell()

#change the price
c.__maxprice=1000
c.sell()

#using setter function
c.setMaxprice(1000)
c.sell()




