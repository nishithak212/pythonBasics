it = 4
while it > 1:
    if it!=3:
        print(it) #Skips printing 3

    it = it-1
print("While loop is completed")

f = 10
while f > 1:
    if f == 9:
        f = f-1 #print of 9 is skipped as the condition matches when f = 9
        continue
    if f == 3:
        break
    print(f)
    f = f-1
print("Break is completed")

