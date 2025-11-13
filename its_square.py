while True: # infinite loop
    user_input = input("enter a number between 0-100 or type 'done': ") #ask user for input
    if user_input == "done": #if the user enters 'done'
        break #break out of the loop
    print(user_input) # print the user input to the console
    try: #try to convert the input to an integer
        user_input = int(user_input) # user_input is now the integer value of the input
        if 1 <= user_input <= 100: # if user_input is between 1 and 100
            print(user_input ** 2) # square the number
        else: # if user_input is not between 1 and 100
            print("out of range") # Notify the user of the error and continue the loop
    except ValueError: #if the input is not a valid integer
        print("Not a valid number!") #Notify the user of the error and continue the loop
        continue #continue the loop