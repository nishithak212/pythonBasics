class BasicCalculator:

    def __init__(self, a, b):
        self.firstNumber = a
        self.secondNumber = b

    def Addition(self):
        return self.firstNumber + self.secondNumber

    def Subtraction(self):
        return self.firstNumber - self.secondNumber

    def Multiplication(self):
        return self.firstNumber * self.secondNumber

    def Division(self):
        if self.secondNumber != 0:
            return self.firstNumber / self.secondNumber
        else:
            return "Division by zero is not allowed."


obj = BasicCalculator(10, 5)
print("Addition:", obj.Addition())
print("Subtraction", obj.Subtraction())
print("Multiplication", obj.Multiplication())
print("Division", obj.Division())