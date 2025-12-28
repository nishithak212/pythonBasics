#file=open('test.txt')

#file.close()

#Another method to open and close file is using below. Using this we need not use close method as the file will
#be closed after the operation is completed-- Optimized way

#Step1: Read the file and store all the lines in list
#Step 2: Reverse the list
#Step 3: Write the list back to the file

with open('test.txt', 'r') as reader: #to open the file in write mention 'w' and to read mention 'r'
    content = reader.readlines() #[ab, b, cat, dog, elephant]
    reversed(content)#[elephant, dog, cat, b, ab]
    with open('test.txt', 'w') as writer:
        for line in reversed(content):
            writer.write(line)


