numbers = [18, 5, 42] #list
while True: #while loop
    entry = input("Enter a number or 'done': ") #Ask user for input
    if entry == 'done': #if the user enters 'done'
        break #break out of the loop
    try: #try to convert the input to an integer
        number = int(entry) # number is now the integer value of the input
        numbers.append(number) #add the number to the list
    except ValueError: #if the input is not a valid integer
        print("Not a valid number.") #Notify the user of the error and continue the loop
even = 0   # even number counter
odd = 0 # odd number counter
for n in numbers: #iterate over the list
    if n % 2 == 0: #if the number is even
        even += 1 #increment the even counter
    else: #if the number is odd
        odd += 1 #increment the odd counter

print(f"Evens: {even}, Odds: {odd}") # This prints the even and odd numbers to the console