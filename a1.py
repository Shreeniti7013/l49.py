class myClass:

#private variable
 __privateVar = 27;


#private method
def __privMeth(self):
    print("I am inside the class myClass")


#Function to print valuue of private variable
def hello(self):
    print("Private variable value:",myClass.__privateVar)

#Object creation and method call
foo=myClass()
foo.hello()
foo.__privMeth
