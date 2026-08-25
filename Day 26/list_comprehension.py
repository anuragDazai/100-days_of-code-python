numbers = [1, 2, 3, 4, 5]
new_list = [n+1 for n in numbers] # iterate through numbers and for each items n, do this first function (n + 1), and append to the new list.
print(new_list)
# [expression for item in iterable]

result = [x**2 for x in range(5)]
# "For each number x in 0 to 4, put x squared into my new list."

name_list = [letter for letter in "Anurag"] # make a list from the name anurag while iterating through its characters.
print(name_list)

new_numbers = [num*2 for num in range(1, 5)]
print(new_numbers)

# conditional list comprehension.

# [expression for item in iterable if condition]

names = ["Anurag", "Mona", "Tina",  "Lily", "Amy", "Julia", "Bella"] 
new_names = [name.upper() for name in names if len(name) < 5]
print(new_names)

