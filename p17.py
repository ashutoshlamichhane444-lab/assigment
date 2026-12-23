# . Given list is [1,2,3,4,"a","b"] 
# append each elements datatypes to separate lists.
num = [1, 2, 3, 4, "a", "b"]
number = []
string = []
for i in num:
    if type(i) == str:
        string.append(i)
    else:
        number.append(i)
print("Numbers:", number)
print("Strings:", string)