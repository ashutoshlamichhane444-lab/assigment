#  Python program that accepts a string and 
# calculate the number of digits and letters


text ="Hancook Boa"
letters = 0
digits = 0
for i in text:
    if i.isalpha():
        letters += 1
    elif i.isdigit():
        digits += 1
print("Letters:", letters)
print("Digits:", digits)
