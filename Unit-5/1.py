
# Demonstration of different errors and exceptions

# 1. Syntax Error
# print("Hello"  # Missing closing bracket

# 2. Name Error
try:
    print(x)
except NameError:
    print("Name Error: Variable is not defined")

# 3. Type Error
try:
    result = 10 + "Hello"
except TypeError:
    print("Type Error: Cannot add integer and string")

# 4. Value Error
try:
    num = int("Python")
except ValueError:
    print("Value Error: Invalid conversion")

# 5. Zero Division Error
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Zero Division Error: Cannot divide by zero")
