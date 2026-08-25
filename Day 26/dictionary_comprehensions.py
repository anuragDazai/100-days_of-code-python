import random

names = ["Anurag", "Mona", "Tina",  "Lily", "Amy", "Julia", "Bella"] 

student_scores = {students:random.randint(1, 101) for students in names} # iterate through each items in names list and assign it as student variable(temporary storage) and then key should be the student name(variable we assigned temporary) and the value should be a random number between  1 to 101 which is done by randint function.

print(student_scores)

# iteration through a dictionary instead of a list.

passed_students = {key:value for (key, value) in student_scores.items() if value >= 65} 

print(passed_students)


# iterate through each items

sentence = "What is the Airspeed Velocity of an Unladen Swallow?"
list = sentence.split()
result = {items:len(items) for items in list}
print(result)


'''
Explanation of each part:
sentence = "What is the Airspeed Velocity of an Unladen Swallow?"

A string variable sentence is initialized with the text.

list = sentence.split()

The .split() method splits the string at each space by default.

This produces a list of words (tokens).

For this sentence, list becomes:

python
['What', 'is', 'the', 'Airspeed', 'Velocity', 'of', 'an', 'Unladen', 'Swallow?']
result = {items: len(items) for items in list}

This is a dictionary comprehension.

It loops through each word in the list.

Sets the word as the key.

Sets the length of the word as the value, using len(items).

Result is a dictionary mapping words to their lengths.

print(result)

Prints the resulting dictionary.

Step-by-step working for your example:
sentence.split() splits the string into words:

python
['What', 'is', 'the', 'Airspeed', 'Velocity', 'of', 'an', 'Unladen', 'Swallow?']
For each word, it calculates the length:

"What" → 4

"is" → 2

"the" → 3

"Airspeed" → 8

"Velocity" → 8

"of" → 2

"an" → 2

"Unladen" → 7

"Swallow?" → 8 (note the question mark is counted as a character)

So, the resulting dictionary is:

python
{
  'What': 4,
  'is': 2,
  'the': 3,
  'Airspeed': 8,
  'Velocity': 8,
  'of': 2,
  'an': 2,
  'Unladen': 7,
  'Swallow?': 8
}
'''


weather_c = {"Monday": 12, "Tuesday": 14, "Wednesday": 15, "Thursday": 14, "Friday": 21, "Saturday": 22, "Sunday": 24} # weather_c.items() returns a tuple consists of  two values, key is 'Monday' and second value is 12 ((monday, 12), (Tuesday, 14)..........)

weather_f = {day:((temp * 9/5) + 32) for day, temp in weather_c.items()} # iterate through each items in the dictionary weather_c and assign temp variable day and temp and then create a new dictionary weather_f with key as day and value as  ((temp * 9/5)+ 32.

print(weather_f)