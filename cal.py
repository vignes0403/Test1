# Simple calculator
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Sum:", a + b)
print("Difference:", a - b)
print("Product:", a * b)

if b != 0:
    print("Division:", a / b)
else:
    print("Division: Cannot divide by zero")

 #testing the pull branch
 #virtual_users = 0
for thread in range(3):
    print(f"Simulating user {thread}... server is starting to sweat.")
    virtual_users += 100
print(f"Boom! {virtual_users} users hit the system. Time for a coffee break!")   