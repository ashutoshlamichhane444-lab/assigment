# 5. Write a Python script that uses a for loop to calculate the sum of all elements in the given list.
# list = [10,20,30,40]
# Your script must:
# Initialize a variable to keep track of the running total.
# Iterate through the data list using a for loop.
# Inside the loop, print the value currently being added and the new running total.
# Finally, print the total sum after the loop finishes.
# Added 10. Running total is 10.
# Added 20. Running total is 30.
# Added 30. Running total is 60.
# Added 40. Running total is 100.
# ------------------------------
# Total Sum: 100
numbers = [10, 20, 30, 40]
total = 0
for i in numbers:
    total += i
    print(f"Added {i}. Running total is {total}.")
print("Total Sum:", total)
