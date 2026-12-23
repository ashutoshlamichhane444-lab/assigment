# A user tries to sign in to a portal where the valid 
# username is 'ram' and the PIN is 123. Write a Python program using a for
#  loop that gives the user up to 3 tries, confirms successful login immediately on a match
# , shows the remaining attempt count after a wrong entry, and prints account blocked once all attempts are used


username = "ram"
pin = 123
print("Attempts available for login: 3")

for i in range(1, 4):
    username1 = input("Enter your username: ")
    pin1 = int(input("Enter your PIN: "))
    if username1 == username and pin1 == pin:
        print("You are successfully logged in")
        break
    else:
        print("Your login failed")
        print("Remaining attempts:", 3 - i)
else:
    print("Account blocked")