grocery = []

while True:
    item=input("What do you want to buy? (Type 'end' to end)")

    if item.lower() == "end":
        break  
    grocery.append(item)

print("Your grocery list ", grocery )