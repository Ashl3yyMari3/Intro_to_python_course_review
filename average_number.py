numbers = [] #empty list
while True: #infinite loop
    number = (input("Enter a number or type 'stop': ")) #ask user for input and store it in a number variable
    if number == "stop": #if the user enters 'stop'
        break #break out of the loop
    try: #try to convert the input to an integer
        number = int(number) # number is now the integer value of the input
        numbers.append(number) #add the number to the list
    except ValueError: #if the input is not a valid integer
        print("Enter valid number") #Notify the user of the error and continue the loop
average = sum(numbers) / len(numbers) #calculate average
print(f"Average: {average:.2f}") #Print the average to the console 
