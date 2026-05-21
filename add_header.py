#Library
import os

#User Details
AUTHOR = "" #Name
EMAIL = ""  #Email

# Ask user for file name
file_name = input("Enter the Python file name (with .py extension): ")

# Check if file exists; if not, create it!
if not os.path.isfile(file_name):
    print(f"File not found. Creating a new file named '{file_name}'...")
    # Opening in 'w' mode automatically creates the file
    with open(file_name, "w") as f:
        pass

# Ask user for description
description = input("Enter a brief description of the program: ")

# Build header
header = (
    f"# Author: {AUTHOR}\n"
    f"# College Email: {EMAIL}\n"
    f"# File Name: {file_name}\n"
    f"# Description: {description}\n"
    f"\n\n"
)

# Read existing content
with open(file_name, "r") as f:
    original_content = f.read()

# Write header + original content (header always at top)
with open(file_name, "w") as f:
    f.write(header + original_content)

print("Header successfully added to the top of the file.")