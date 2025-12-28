#If else loop

greeting = "Good Morning"
a=4

if a > 2:
#if greeting == "Good Morning":
    print("Condition matches")
else:
    print("Condition did not match")
print("if else condition code is completed")

#For Loop
#Loop helps to iterate through each and every element in the list
obj =[2, 3, 5, 7, 9]
for i in obj: #iterates through each element in the list
   # print(i) #prints the elements in the list 2 3 5 7 9
    print(i*2) #prints multiples of 2 (4 6 10 14 18)

#print sum of first 5 natural numbers 1+2+3+4+5=15
#range(i,j) then it iterates from (i,j-1)
summation = 0
for j in range(1,6):
    summation = summation + j
    print(j) # 1 2 3 4 5
print(summation) # 15

print("****** Skipping 2 indexes ********")
for k in range(1,10,2):
    print(k) #prints 1 3 5 7 9

print("****** Skipping first index ********")
for m in range(10): #starts from 0 if starting index is not given and takes n-1 as the limit. In this case 10-1=9
    print(m) #prints 0 to 9 numbers

#if elif else
hour = 4

if 5<= hour <= 11 :
    print("Good Morning")

elif 12<= hour <= 17:
    print("Good Afternoon")

elif 18<= hour <= 21:
    printf("Good Evening")

else:
    print("Good Night")

print("Greeting code has completed")