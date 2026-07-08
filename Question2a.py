# ===========================================================
# DTS 216 Assignment
# Question 2(a)
# File Handling
#
# Name: Bamigbala Adeolu Quadri
# Matric Number: DSA/2024/1050
# ===========================================================

try:
    # Open and read the file
    with open("sample.txt.txt", "r") as file:
        content = file.read()

    # Count the number of words
    words = content.split()
    word_count = len(words)

    # Write the result into another file
    with open("result.txt", "w") as result:
        result.write(f"Total Number of Words: {word_count}")

    print("File read successfully.")
    print("Total Number of Words:", word_count)
    print("The result has been saved in result.txt")

except FileNotFoundError:
    print("Error: sample.txt does not exist.")
