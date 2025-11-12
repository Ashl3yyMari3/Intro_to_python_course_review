words = [] # empty list of words to store user input
while True: # infinite loop
    word = input("Enter a word or 'done': ") # ask user for input and store it in word variable
    if word == 'done': # if user enters 'done'
        break # break out of the loop
    words.append(word) # add the word to the list

print("Total words:", len(words)) # total number of words in the list
if words: # if the list is not empty
    print("Longest word:", max(words, key=len)) # longest word in the list
else: # if the list is empty
    print("No words entered!") # notify the user of the error and continue the loop
print("Joined:", "-".join(words)) # joined list of words