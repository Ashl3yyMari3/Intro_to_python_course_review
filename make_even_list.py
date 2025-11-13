def make_even_list(nums): # call the function
    evens = [] # initialize empty list
    for num in nums: # iterate over the list of numbers
        if num % 2 == 0: # if the number is even
            evens.append(num) # add the number to the list
    return sorted(evens) # return the sorted list of even numbers
print(make_even_list([7, 2, 9, 10, 4])) # print the sorted list of even numbers to the console