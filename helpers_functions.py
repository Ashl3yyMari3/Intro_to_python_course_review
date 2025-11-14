def item_total(count, price): # define item_total function with two parameters count and price
    return count * price # return the product of count and price

def grand_total(adults, children): # define grand_total function with two parameters adults and children
    return adults + children # return the sum of adults and children

# Input and validation outside functions
while True: # infinite loop
    try: # try to convert the input to an integer
        adult_tix = int(input("Enter number of Adult tickets: ")) # convert input to integer
        child_tix = int(input("Enter number of Child tickets: ")) # convert input to integer
        if adult_tix >= 0 and child_tix >= 0: # if both inputs are positive integers
            break # break out of the loop
        else: # if either input is negative
            print("Numbers must be 0 or more.") # Notify the user of the error and continue the loop
    except ValueError: #if the input is not a valid integer
        print("Enter whole numbers only.") #Notify the user of the error and continue the loop

adult_price = 12.50 # set price for adults
child_price = 8.00 # set price for children

adults_total = item_total(adult_tix, adult_price) #  total for adults
children_total = item_total(child_tix, child_price) # total for children
total = grand_total(adults_total, children_total) # grand total

print(f"Adults:   ${adults_total:.2f}") # print adults total to the console
print(f"Children: ${children_total:.2f}") # print children total to the console
print(f"Grand Total: ${total:.2f}") # print grand total to the console