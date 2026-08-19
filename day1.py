name = input("Enter your name: ")
college = input("Enter your college name: ")
branch = input("Enter your branch: ")

print("\n--- Student Details ---")
print("Name:", name)
print("College:", college)
print("Branch:", branch)

num1 = int(input("\nEnter first number: "))
num2 = int(input("Enter second number: "))

print("Sum:", num1 + num2)
print("Difference:", num1 - num2)
print("Product:", num1 * num2)

if num2 != 0:
    print("Division:", num1 / num2)
else:
    print("Division is not possible because second number is 0.")
