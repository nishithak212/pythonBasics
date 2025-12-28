# Function to greet the user
def GreetUser(username):
    print("Hello, " + username + "! Welcome to the Python course.")


# Function call with your name
GreetUser("John")

#******* Average Calculator *********#
def CalculateAverage(num1,num2,num3):
    return (num1+num2+num3)/3

avg = CalculateAverage(10,20,30)
print("The average of 10, 20 and 30 is",avg)