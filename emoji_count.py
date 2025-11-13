emoji_input = input("Enter line of text with emojis: ") # Ask user for input and store it in emoji_input variable
print(emoji_input) # Print the input to the console
counts = {} # empty dictionary
for char in emoji_input: # iterate over the characters in the input
    # check if char is an emoji you want
    if char in ["🙂", "😂", "❤️"]: # if char is an emoji you want
        if char in counts: # if char is already in the dictionary
            counts[char] += 1 # increment its count by 1
        else: # if char is not in the dictionary
            counts[char] = 1 # set its count to 1
print(counts) # Print the dictionary to the console
top = sorted(counts.items(), key=lambda x: x[1], reverse=True) # sort the dictionary by value in descending order
print(top[:3])  # print the top 3 items to the console