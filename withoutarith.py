# Write a program to find a number whether it is even or odd without using arithmetic operators

# a = int(input("Enter your number: "))
# if a & 1:
#     print(f"{a} is an odd number.")
# else:
#     print(f"{a} is an even number.")

# Identify if number is power of two without using arithmetic operators

a = int(input("Enter your number: "))
if a > 0 and (a & (a - 1)) == 0:
    print(f"{a} is a power of two.")
else:
    print(f"{a} is not a power of two.")