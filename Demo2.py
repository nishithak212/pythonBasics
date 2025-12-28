#List is a data type that allows multiple values to be stored and the values stored in it
#can be of different data types

#List data type is not immutable. Which means, list behavior can be changed
#List uses square brackets []

values = [1, 2, 3, "star", 4, 5.5]

print(values[0]) #1
print(values[4]) #4

## DIFFERENT OPERATIONS WE CAN PERFORM ON THE LIST ##
#to print last item in the list
print(values[-1]) #5.5

#to get partial values from the list for e.g. values from index 1 to index 4
print(values[1:4]) #[2, 3, 'star']

#to insert values in the list
values.insert(4,"galaxy")
print(values) #[1, 2, 3, 'star', 'galaxy', 4, 5.5]

#to add a new value to the end of the list
values.append("End")
print(values) #[1, 2, 3, 'star', 'galaxy', 4, 5.5, 'End']

#to update a value in the list with a new value.
values[3]="STAR"
print(values) #[1, 2, 3, 'STAR', 'galaxy', 4, 5.5, 'End']

#to delete value from the list
del values[0]
print(values)  #[2, 'STAR', 'star', 'galaxy', 4, 5.5, 'End']


#Tuple

#Tuple data type is  immutable. Which means, tuple behavior cannot be changed once defined
#Tuple uses round brackets ()
val=(1, 2, "star", 4.5)
print(val[1]) #2

#trying to update value in index 2 to "STAR"
#val[2] = "STAR"
print(val)

#Dictionary data type
#Unodered sequence of data of key-value pair form.
#Dictionaries are written in curly brackets {}
dic = {"a":2, 4:"bcd", "c":"Hello World"}
print(dic) #{'a': 2, 4: 'bcd', 'c': 'Hello World'}

#to print a certain key-value
print(dic[4]) #bcd
print(dic["c"]) #Hello World

#Create dictionary at run time and add data into it
dict ={} #empty dictionary

#pass values to the empty dictionary
dict["firstname"] = "Winnie"
dict["lastname"] = "Pooh"
dict["age"] = 1
print(dict) #{'firstname': 'Winnie', 'lastname': 'Pooh'}
print(dict["lastname"]) #Pooh






