#Filter and Reduce Assignment
#1. Filter Strings by Length
#Given a list of strings, use filter() to create a new list containing only the strings with a length greater than 5.
#Example

words = ["apple", "banana", "cat", "dog", "elephant", "frog"]
b = filter(lambda w: len(words) > 5, words)
print(list(b))
#2. Filter Students by Grade
#Given a list of dictionaries, where each dictionary represents a student with name and grade keys, use filter() to extract students with a grade of 90 or higher.
#Example
students = [
    {"name": "Alice", "grade": 85},
    {"name": "Bob", "grade": 92},
    {"name": "Charlie", "grade": 78},
    {"name": "David", "grade": 95}
]
for x in students:
 c= filter(lambda s:s["grade"] > 90, students)

print(list(c))

words = ["Python", "is", "awesome", "!"]
# Concatenate Strings
#Given a list of strings, concatenate them into a single string using reduce.
#Example :
from functools import reduce

words = ["Python", "is", "awesome", "!"]

# Concatenate all words into a single string
result = reduce(lambda a, b: a + " " + b, words)
print(result)
#4. Find the Maximum Element
#Given a list of numbers, find the maximum element using reduce.
#Example:
	numbers = [10, 3, 25, 7, 18]
from functools import reduce

numbers = [10, 3, 25, 7, 18]

# Find the maximum number
max_num = reduce(lambda a, b: a if a > b else b, numbers)
print(max_num)
#5. Flatten a List of Lists
#Given a list of lists, flatten it into a single list using reduce.
#Example:
	list_of_lists = [[1, 2], [3, 4], [5, 6]]

from functools import reduce

list_of_lists = [[1, 2], [3, 4], [5, 6]]

# Flatten the nested lists into a single list
flattened = reduce(lambda a, b: a + b, list_of_lists)
print(flattened)
