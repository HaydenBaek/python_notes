# String Formatting Examples

# format() method
print("I earned {0} in {1}".format(98.5, "Architecture"))
print("I earned {} in {}".format(98.5, "Architecture"))
print("I earned {0} in {1} and {0} in {2}".format(65, "Comm", "Math"))
print("I earned {grade} in {course}".format(grade=65, course="Comm"))

grades = (98.5, 65)
print("I earned {g[0]} and {g[1]}".format(g=grades))

import math
print("Pi equals {m.pi}".format(m=math))
print("Pi equals {m.pi:.3f}".format(m=math))


# f-strings
grade = 98.5
course = "C"
print(f"I earned {grade} in {course}")

name = "oop 2 with python"
print(f"My favourite course is {name.title()}!")

pi = 3.1415926
print(f"Pi rounded to 2 decimals: {pi:.2f}")


# % operator
print("My num %d" % 17)
print("%f" % 3.14)
print("%s" % "Oliver")
print("%X" % 17)
print("%e" % 314)


# print examples
age = 20
print("Hello world")
print("Hello world", end=" ")
print("I'm", age, "years old")


# escape sequences
print("Single Quote: \'")
print("Double Quote: \"")
print("Tab:\tTab")
print("Backspace:\bX")
print("New line:\nNext line")
print("Carriage return:\rOverwrite")


# long string
string_long = "This is a very long string " \
              "that I wrote to help somebody " \
              "who had a question about " \
              "writing long strings in Python"

print(string_long)


#IMmutable TYpes
int()
float()
complex()
str()
tuple()
bytes()
frozenset()

# immutability (strings)
word = "supercalifragilisticexpialidocious"
word = word.title()
print(word)


# assignment vs mutation
a = 2.5
print(id(a))
a = a + 0.0456
print(id(a))


# sequence types
my_string = "hello"
my_list = [10, "abc"]
my_tuple = (3, 7.0, -39)
print(len(my_string), len(my_list), len(my_tuple))


# list basics
student_data = ["A022343234", [99, 70, 85.0], "P"]
print(student_data[0])
print(student_data[-1])
print(len(student_data))


# list mutation
numbers = [1, 2, 3]
numbers.append(4)
numbers.pop(1)
numbers.remove(3)
numbers[0] = 99
print(numbers)


# list sorting
values = [5, 1, 4, 2]
values.sort()
print(values)

new_values = sorted(values)
print(new_values)


# membership operators
colours = ["red", "white", "cerulean"]
print("cerulean" in colours)
print("magenta" not in colours)


# string membership
request_str = "GET index.html HTTP/1.1"
if "/1.1" in request_str:
    print("HTTP protocol 1.1")

if "HTTPS" not in request_str:
    print("Unsecured connection")


# tuples
coords = (45.4236, 75.7009)
print(coords[0], coords[1])
print(len(coords))


# dictionary basics
my_dict = {"name": "Lwaxana Troi"}
my_dict["age"] = 40
my_dict[1] = "COMP3522"
print(my_dict)


# dictionary keys must be immutable
my_dict[()] = "empty tuple key"
print(my_dict)


# deleting dictionary entries
del my_dict[1]
print(my_dict)


# dictionary views
meals = {"bfast": "egg", "lunch": "poke", "dinner": "spinach"}
keys = meals.keys()
values = meals.values()
items = meals.items()

print(keys)
print(values)
print(items)


# views are dynamic
del meals["lunch"]
print(items)


# for loop with list
nums = [2, 1, 1, 500]
total = 0
for val in nums:
    total += val
print(total)


# for loop with tuple unpacking
people = [("James", 22), ("Danica", 35), ("Rohit", 28)]
for name, age in people:
    if age > 30:
        print(f"Name: {name}, Age: {age}")
        break


# for loop with continue
for ch in "string":
    if ch == "i":
        continue
    print(ch)


# range loop
for x in range(0, 5):
    print(x)


# while loop
i = 1
while i < 6:
    print(i)
    i += 1