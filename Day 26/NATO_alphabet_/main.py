student_dict = {
    "student": ["Angela", "James", "Lily"], 
    "score": [56, 76, 98]
}

#Looping through dictionaries:
for (key, value) in student_dict.items():
    #Access key and value
    pass

import pandas
student_data_frame = pandas.DataFrame(student_dict)

#Loop through rows of a data frame
for (index, row) in student_data_frame.iterrows():
    #Access index and row
    #Access row.student or row.score
    pass

# Keyword Method with iterrows()
# {new_key:new_value for (index, row) in df.iterrows()}

#TODO 1. Create a dictionary in this format:
{"A": "Alfa", "B": "Bravo"}

alphabets = pandas.read_csv('Day 26\\NATO_alphabet_\\nato_phonetic_alphabet.csv')

key_bindings = {row.letter: row.code for (index, row) in alphabets.iterrows()}

print(key_bindings)

#TODO 2. Create a list of the phonetic code words from a word that the user inputs.

user_input = input("Enter your name: ")
name_list = [letter for letter in user_input]

phonetic_code = [key_bindings[letter.upper()] for letter in name_list]

print(phonetic_code)
'''We use key_bindings.get(letter.upper(), '?') to look up the code for each letter (converted to uppercase because your keys are likely uppercase).

If the letter is not found (like space or punctuation), it returns '?' as a placeholder.

This creates a list of phonetic codes corresponding to input letters.'''
# print(alphabets)