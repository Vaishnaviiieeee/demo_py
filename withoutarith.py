# Write a program to find a number whether it is even or odd without using arithmetic operators

# a = int(input("Enter your number: "))
# if a & 1:
#     print(f"{a} is an odd number.")
# else:
#     print(f"{a} is an even number.")

# Identify if number is power of two without using arithmetic operators

# binary number of 2,4,8,12,24 is 10,100,1000,1100,11000 respectively.

# binary number of 1,3,7,15,31 is 1,11,111,1111,11111 respectively. 

# a = int(input("Enter your number: "))
# if a > 0 and (a & (a - 1)) == 0:
#     print(f"{a} is a power of two.")
# else:
#     print(f"{a} is not a power of two.")

# 
# XOR is denoted by :  ^
# a^ a = 0
# a ^ 0 = a

# print the unique numberin array where every other number is present twice without using arithmetic operators.

# arr = [1,1,2,3,3,4,5,5,4]
# unique = 0
# for num in arr:
#     unique ^= num
# print(f"The unique number is: {unique}")

# Leetcode question 231: given an integer n , return truee if it is a power of two. Otherwise, return false. An integer n is a power of two, if there exists an integer x such that n == 2^x.
# n = int(input("Enter your number: "))
# if n > 0 and (n & (n - 1)) == 0:
#     print(f"{n} is a power of two.")
# else:
#     print(f"{n} is not a power of two.")

# Leetcode question 136: given an non-empty array of integers, every element appears twice except for one. Find that single one without using arithmetic operators.
# arr = [4,2,3,3,2,7,9,7,5,1,9,5,1]
# unique = 0
# for num in arr:
#     unique ^= num
# print(f"The unique number is: {unique}")

# Leetcode question 268: Given an array nums containing n distinct numbers in the range [0, n], return the only number in the range that is missing from the array without using arithmetic operators.
nums = [0, 1, 2, 3, 4, 5, 7]
n = len(nums)
missing = n
for i in range(n):
    missing ^= i ^ nums[i]
print(f"The missing number is : {missing}")
