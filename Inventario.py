#Validate the NAME
name = ""
is_valid = False

while name == "" or is_valid == False:
    name = input("Enter the product name: ")
    
    if name == "":
        print("Error: The name cannot be empty..")
    else:
        try:
            # We tried to convert the name into a number.
            float(name)
            # If it succeeds, it means the user entered a number.
            print("Error: The name cannot be a number.")
            es_valid = False
        except ValueError:
            # ¡So the name is correct.!
            es_valid = True

# 2. Confirm the PRICE
price = -1.0
while price< 0:
    try:
        price = float(input("Enter the product price: "))
        if price < 0:
            print("Error: The price must be a positive number..")
    except ValueError:
        print("Error: Enter a number(example: 10.50).")

# 3. Validate the QUANTITY

amount = -1
while amount < 0:
    try:
        amount = int(input("Enter the product quantity: "))
        if amount < 0:
            print("Error: The amount must be a positive number..")
    except ValueError:
        print("Error: Enter an integer (example: 5).")

# Calculate the total cost
total_cost = price * amount

# Show results
print("------------------------------")
print("Product:", name)
print("Price:", price)
print("Amount:", amount)
print("Total to pay:", total_cost)