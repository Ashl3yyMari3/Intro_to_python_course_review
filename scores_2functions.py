def collect_scores(): # collects scores from user
    scores = [] # stores scores in a list
    while True: # infinite loop
        entry = input("Enter score 0-100 or 'done':") # asks user for input
        if entry == "done": # if user enters 'done'
            break # break out of the loop
        try: # try to convert the input to an integer
            score = int(entry) # score is now the integer value of the input
            if 0 <= score <= 100: # if score is between 0 and 100
                scores.append(score) # add the score to the list
            else: # if score is not between 0 and 100
                print("Score must be 0-100.") # Notify the user of the error and continue the loop
        except ValueError: # if the input is not a valid integer
            if entry != "done": # if the input is not 'done'
                print("Invalid entry") # Notify the user of the error and continue the loop
    return scores # return the list of scores


def analyze(scores): # analyzes scores and counts them by grade
    buckets = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0} # initialize empty dictionary of buckets with keys "A", "B", "C", "D", "F"
    for score in scores: # iterate over the list of scores
          if score >= 90: # if score is greater than or equal to 90
            buckets["A"] += 1 # increment the count for grade "A"
        elif score >= 80: # if score is greater than or equal to 80
            buckets["B"] += 1 # increment the count for grade "B"
        elif score >= 70: # if score is greater than or equal to 70
            buckets["C"] += 1 # increment the count for grade "C"
        elif score >= 60: # if score is greater than or equal to 60
            buckets["D"] += 1 # increment the count for grade "D"
        else: # if score is less than 60
            buckets["F"] += 1 # increment the count for grade "F"
    return buckets # return the dictionary of buckets


scores = collect_scores() # call the collect_scores function
buckets = analyze(scores) # call the analyze function
print("\nGrade Counts:")  #print header
for grade in ["A", "B", "C", "D", "F"]: #iterate over the keys of the dictionary buckets
    print(f"{grade}: {buckets[grade]}") #print the key and its value to the console