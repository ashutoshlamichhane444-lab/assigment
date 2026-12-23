# . Python program to count the space of a given string
text = input("Enter a string: ")
count = 0
for i in text:
    if i == " ":
        count += 1
print("Total spaces:", count)