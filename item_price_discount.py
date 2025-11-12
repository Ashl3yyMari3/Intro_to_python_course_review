items = [] #initialize empty list of tuples (name, price)
for i in range(3): #loop for 3 items
    name = input("Enter item name: ") #Ask user for item name and store it in name variable
    price = float(input("Enter item price: ")) #Ask user for item price and store it in price variable
    items.append((name, price)) #append the tuple (name, price) to the list items

subtotal = sum(price for name, price in items) #calculate subtotal by summing the prices in the list items

if subtotal >= 50: # if subtotal is greater than or equal to 50
    discount = subtotal * 0.10 # calculate discount as 10% of subtotal
else: # if subtotal is less than 50
    discount = 0.0 # set discount to 0

grand_total = subtotal - discount # calculate grand total by subtracting discount from subtotal

print("\nReceipt:")  # print receipt header
for name, price in items: #iterate over the list of tuples (name, price)
    print(f"{name}: ${price:.2f}") # print item name and price to the console
print(f"Subtotal: ${subtotal:.2f}") # print subtotal to the console
print(f"Discount: ${discount:.2f}") # print discount to the console
print(f"Grand Total: ${grand_total:.2f}") # print grand total to the console
