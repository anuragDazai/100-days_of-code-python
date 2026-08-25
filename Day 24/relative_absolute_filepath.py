'''
Imagine your computer is like a big house with many rooms and boxes inside.

The root folder is like the front door of the house. It is the main starting point.

Inside the house, there are many folders (like rooms) and inside them, more folders or files (like boxes or toys).

Absolute Filepath:
This is like giving the full address to a toy inside the house.

You start from the front door (root folder) and say exactly where to go.

For example, if you want to find a toy car, you say:
“Go to the front door → living room → toy box → toy car.”

In computer words, it looks something like:
/home/kidsroom/toys/toycar.txt

This always tells exactly where the file is, no matter where you are.

Relative Filepath:
This is like giving directions from where you already are in the house.

If you are already in the living room, you just say:
“Go to the toy box → toy car.”

In computer words, if you are in “kidsroom,” you might say:
toys/toycar.txt

It depends on where you start, so it’s shorter but only works if you know your starting point.

Summary:
The root folder is the front door of the computer.

Absolute paths are full addresses starting from the front door.

Relative paths are shorter directions from where you already are.
'''

'''
1. Writing Absolute Filepaths:
Start with the root folder (the front door) which is shown as a slash / in most computers.

Then write each folder you go into, separated by slashes /.

Finally, write the file name at the end.

Example:

If the file is inside the folder "toys" which is inside "kidsroom" which is inside "home," you write:

text
/home/kidsroom/toys/toycar.txt
It always starts with / (meaning from the root folder).

This is the full address, no matter where you are.

2. Writing Relative Filepaths:
Start from where you currently are (your current folder).

Write the path to the file or folder from there.

You do NOT start with a slash / here, because it's not from the root.

Example:

If you are inside the "kidsroom" folder already, and want to go to the file inside "toys," you write:

text
toys/toycar.txt
Or, if you want to go up one folder first, you use .. to mean "go up one level".

Example:

If you are inside “toys” folder, but want to go to a file in “kidsroom” (one level up), you write:

text
../somefile.txt| we can use ../../ to jump back two levels of folders.

./somefile/file.txt ( it says check in the current directory for somefile and inside that find file.txt)
'''