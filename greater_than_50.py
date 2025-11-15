numbers = [] #create an empty list
while True: #infinite loop
    number = input("Enter a number or type 'done': ") #ask user for input and store it in a number variable
    if number == 'done': #if the user enters 'done'
        break #break out of the loop
    try: #try to convert the input to an integer
        number = int(number) # number is now the integer value of the input
        if number > 50: #if the number is greater than 50
            numbers.append(number) #add the number to the list
        else: #if the number is less than 50
            print("Only greater then 50") #Notify the user of the error and continue the loop
    except ValueError: #if the input is not a valid integer
        print("Not a valid number!") #Notify the user of the error and continue the loop

average = sum(numbers) / len(numbers) #calculate average
print(numbers) #Print the list of numbers to the console
print(f"Average: {average:.1f}") #Print the average to the console