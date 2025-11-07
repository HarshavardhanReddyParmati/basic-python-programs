# Program to find the second largest number in a list

def second_largest(nums):
    unique_nums = list(set(nums))  # remove same numbers if repeated
    unique_nums.sort()             # arrange numbers in ascending order
    return unique_nums[-2]         # take the second last number (second biggest)

numbers = [10, 20, 4, 45, 88, 99] # example
print("Reversed string:", reverse_string(string))
