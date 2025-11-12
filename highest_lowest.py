numbers = [] #empty list
while True: #infinite loop
    entry = input("Enter a number or 'end': ") #ask user for input
    if entry == "end": #if the user enters 'end'
        break #break out of the loop
    try: #try to convert the input to an integer
        number = int(entry) # number is now the integer value of the input
        numbers.append(number) #add the number to the list
    except ValueError: #if the input is not a valid integer
        print("Not a valid number!") #Notify the user of the error and continue the loop
if numbers: #if the list is not empty
    print("Highest:", max(numbers)) #highest number in the list
    print("Lowest:", min(numbers)) #lowest number in the list
else: #if the list is empty
    print("No numbers entered!")    #notify the user of the error and continue the loop