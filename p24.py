# 24. Python program to calculate the sum of all the even numbers 
# within the given range.
sum = 0
num = int(input("Enter a number: "))
for i in range(1, num + 1):
    if i % 2 == 0:
        sum = sum + i
print(sum)