ItemsInCart = 0
#for e.g. there is a code to add 2 items to cart and expectation is cart to have 2 items
if ItemsInCart != 2:
    # raise Exception("Product cart count does not match")
    pass

#assert(ItemsInCart == 2)

#try and catch(except) mechanism

try:
    with open('test.txt') as reader:
        reader.read()

except:
    print("Some how I reached this block because there is failure in try block")

try:
    with open('test.txt') as reader:
        reader.read()

except Exception as e:
    print(e)

finally:
    print("cleaning up records")

