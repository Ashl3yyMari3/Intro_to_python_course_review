def get_date(): # call this function get_date()
    """Ask user for name, birthdate, and today’s date; return all three."""
    name = input("Enter name: ") # Ask user for name and store it in name variable
    date = input("Enter birthday (YYYY-MM-DD): ") # Ask user for birthdate and store it in date variable
    today = input("Enter today's date (YYYY-MM-DD): ") # Ask user for todays date and store it in today variable
    return name, date, today # return the three variables name, date, today


def calculate_age(birthdate, today): # call this function calculate_age()
    """Calculate age given birthdate and today, both in YYYY-MM-DD format."""
    age = int(today[:4]) - int(birthdate[:4]) # calculate age
    if today[5:] < birthdate[5:]: # Check if today is before birthdate
        age -= 1 # subtract 1 from age if today is before birthdate
    return age # return age

def print_birthday_message(name, birthdate, today): # call this function print_birthday_message()
    """Print birthday message or age based on the dates."""
    if birthdate[5:] == today[5:]: # Checking if birthdate and today are on the same day
        print(f"It’s {name}’s birthday!") # Print birthday message if birthdate and today are on the same day
    else: # If birthdate and today are not on the same day
        age = calculate_age(birthdate, today) # Calculate age based on birthdate and today
        print(f"{name} is {age} years old.") # Print age if birthdate and today are not on the same day

name, birthdate, today = get_date() # call the get_date() function and store the three returned variables in name, birthdate, today
print_birthday_message(name, birthdate, today) # call the print_birthday_message() function with the three returned variables