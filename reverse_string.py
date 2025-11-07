# Program to reverse a string

# Defining a function to reverse a word
def reverse_string(s):
    return s[::-1]  # [::-1] reverses the string

string = input("Enter a string: ")  # Take input from the user


print("Reversed string:", reverse_string(string)) # Prints the reversed string

