name = input("Enter your name: ")
age = int(input("Enter your age: "))
marks = float(input("Enter your marks: "))

print("\nStudent Information")
print("Name:", name)
print("Age:", age)
print("Marks:", marks)

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)

if num2 != 0:
    print("Division:", num1 / num2)
else:
    print("Division by zero is not possible")

  num = int(input("Enter a number: "))

if num > 0:
    print("Positive number")
elif num < 0:
    print("Negative number")
else:
    print("Zero")

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")

    num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)

    n = int(input("Enter the limit: "))

total = 0

for i in range(2, n + 1, 2):
    total += i

print("Sum of even numbers:", total)
