# Import only the necessary functions from the random module for efficiency
from random import choice, shuffle, randint

# Define lists of possible characters for the password
letters = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
    'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
    'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'
]
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

# Create an empty list to hold the password characters
password_list = []

# Add a random number of letters (between 8 and 10) to the password_list
# Each letter is chosen at random from the 'letters' list
password_list += [choice(letters) for _ in range(randint(8, 10))]

# Add a random number of symbols (between 2 and 4) to the password_list
# Each symbol is chosen at random from the 'symbols' list
password_list += [choice(symbols) for _ in range(randint(2, 4))]

# Add a random number of numbers (between 2 and 4) to the password_list
# Each number is chosen at random from the 'numbers' list
password_list += [choice(numbers) for _ in range(randint(2, 4))]

# At this point, password_list has all letters first, then symbols, then numbers
# To make the password more secure, shuffle the list to randomize the order
shuffle(password_list)

# Convert the shuffled list of characters into a single string
# This is done using the string method .join(), which is efficient and pythonic
password = "".join(password_list)

# Print the generated password to the console
print(f"Your password is: {password}")
