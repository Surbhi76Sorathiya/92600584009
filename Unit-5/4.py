
# Demonstration of assert statement

def check_age(age):
    assert age >= 18, "Age must be 18 or above"

    print("You are eligible to vote")

try:
    age = int(input("Enter your age: "))
    check_age(age)

except AssertionError as e:
    print("Assertion Error:", e)
