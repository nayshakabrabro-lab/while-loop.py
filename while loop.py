# Program to count the digits in a number

num = int(input("Enter a number: "))

count = 0
temp = num

while temp > 0:
    temp = temp // 10
    count = count + 1

print("Number of digits =", count)