# Write a python program to print the contents of a directory using the os module.

# we can use chatgpt to survive in this modern era so hahhaaaaaa

import os

# Specify the directory path
path = "C:/PYTHON ENTRY/CHAPTER 1 PRACTISE SET"

# Print the contents of the directory
contents = os.listdir(path)

print("Contents of the directory:")
for item in contents:
    print(item)
