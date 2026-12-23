# 4. Write a Python program to calculate the subtotal for 
# a shopping cart using a dictionary of item prices. Loop through the items in cart: if an item exists in prices,
#  add its price to subtotal;
#  otherwise, record it in a missing list. Finally, print both the subtotal and the list of missing items.
shopping = {
    "shoes": 10000,
    "apple": 100,
    "gucci Bag": 111111111111111
}

cart = ["shoes", "apple", "gucci Bag", "Watch"]
subtotal = 0
missing = []

for item in cart:
    if item in shopping:
        subtotal += shopping[item]
    else:
        missing.append(item)

print("Subtotal:", subtotal)
print("Missing items:", missing)