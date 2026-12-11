grocery = []

while True:
    item=input("What do you want? (type 'end' to finish)")
    if item.lower() == "end":
        break
    grocery.append(item)

print ("Your grocery list:", grocery)
