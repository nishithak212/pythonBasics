with open('test.txt', 'r') as file:
    count = 0
    for line in file:
        count =  count + 1
   # print("{} {}".format("Total number of lines:", count)) #older way to print
    print(f'Total number of lines:{count}') #latest way to print
    #OUTPUT Total number of lines:4