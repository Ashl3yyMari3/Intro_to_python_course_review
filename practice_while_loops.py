while True: # infinite loop
    distance = float(input("Enter distance in km")) #Asks user for distance
    minutes = float(input("Enter time in minutes"))#Asks user for time
    if distance > 0 and minutes > 0: #if distance and time are positive
        break #break out of the loop
    else: #if distance or time is negative
        print("Try Again") #Notify the user of the error and continue the loop

pace = minutes / distance #calculate pace
print(f"{pace:.2f} min/km") #Print the pace to the console

