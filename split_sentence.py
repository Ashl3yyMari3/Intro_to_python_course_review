sentence = input("Enter a full sentence: ") #Ask user for input and store it in sentence variable
words = sentence.split() #split the sentence into words and store them in words variable
print("Number of words:", len(words)) #Print the number of words in the sentence to the console
for word in words: #iterate over the words in the sentence
    print(f"{word}: {len(word)}") #Print the word and its length to the console
if not words: #if the words list is empty
    print("No words entered.") #Notify the user of the error and continue the loop