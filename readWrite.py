file = open('test.txt') #(to open the file, and assign an object to it

#print(file.read()) #read all the contents of file and print the contents of the file.

#print(file.read(4)) # Read n number of charecters by

#print(file.readline()) #Read a single line at the time of run time. This will read line 1 from the test.txt file and prints #ab
#print(file.readline()) #Reads line number 2 from the text.txt file and prints #b

#file.close() #Always good to close file after opening and required operations or tasks are completed



#******** Print all the contents of the file line by line using readline() method ********#
# line = file.readline()
# while line!="":
#     print(line)
#     line = file.readline()
# print("End of File")
# file.close()
#OUTPUT start
#ab
#b
#cat
#dog
#elephant
#End of File
#OUTPUT end

#each and every line will be stored in a list when using readlines() method
for line in file.readlines():
    print(line)
file.close()






