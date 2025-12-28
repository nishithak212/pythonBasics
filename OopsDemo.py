#classes are user defined blueprint or prototype

#Class will have methods, class variables, instant variables, constructor etc

#Functions when used in a class are called methods

class Calculator:
    num = 100 #class variables

    #default constructor declaration
    def __init__(self,a,b):
        self.firstNumber = a #instance variable
        self.secondNumber = b #instance variable
        print("I am called automatically when object is created")

    def getData(self):
        print("I am now executing as a method in class")

    def Summation(self):
        return self.firstNumber + self.secondNumber + Calculator.num #self.num or Calculator.num i.e. ClassName.classVariable

obj=Calculator(2,3) #syntax to create objects in python for a class
obj.getData()
print(obj.num)
print(obj.Summation())

obj1=Calculator(4,5)
obj1.getData()
print(obj1.num)
print(obj1.Summation())
