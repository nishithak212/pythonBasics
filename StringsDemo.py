string = "RahulShettyacademy.com"
string1="consulting firm"
string3="RahulShetty"

print(string[1]) #a

#to print substring
print(string[0:5]) #rahul

#concatenate two strings
print(string[0:5] + string1) #rahulconsulting firm
print(string+string1) #rahulshettyacademyconsulting firm

#To verify if one string is present in another string - Substring check
print(string3 in string) #True

#Split string
var = string.split(".") #This forms a list where it separates the string "RahulShettyacademy.com" at dot(.)
print(var) #['RahulShettyacademy', 'com']
#extract particular index
print(var[0]) #RahulShettyacademy

#Trim the string - Strip in python
string4 = " great "
print(string4.strip())

#Remove beginning (left) white spaces
print(string4.lstrip())

#Remove end (right) white spaces
print(string4.rstrip())



