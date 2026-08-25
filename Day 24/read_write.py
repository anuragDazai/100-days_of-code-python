# we can use open(filename) to open a file in python

'''
file = open('Day 24\my_file.txt')  # this is simply opening a file not anythong else!
contents = file.read()     # read the contents of the opened file and save it in a string variable called "contents".
print(contents)   # display whatever we got from reading our file in the above line, to the console window in which python is running.
file.close()  # close that particular file you just opened earlier, so it doesn't takeup any memory space when run by Python interpreter!
'''


# we can use with open(filename) as f  instead of open and file.read() and then simply closing the opened file as soon as our code is done with that block
 
with open("Day 24\my_file.txt", "w") as file:
	contents = file.read()
	print(contents) # as soon as the last line of the code done running, it'll automatically close all opened files and release any memory that had been allocated to those files during their life time.


'''
# we can write into a file in python, instead of only reading.

with open("Day 24\my_file.txt", mode="a") as file: # when we open a file we have to specify what mode we want to open like r =  read and w = write. and a = append, etc. here.
	contents = file.write("\nThis line is written by python program!")
'''
# we can create a file too if there's no file of that name present already!

'''
with open("Day 24\my_new_file.txt", mode="w") as file: # with <function> as file.
    content = file.write("This text was written to this new file created in the above line by python interpreter!")
'''