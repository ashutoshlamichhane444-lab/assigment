# 14.  Write a program that counts the total number of vowels and consonants in
#  a given sentence, ignoring spaces and special characters. 

# given input: 

# 'Loops are Fun'

# expected Output:

# vowels: 5

# consonants: 7
sentence="Bazingaaa Boyyy"
vowel=0
consonants=0

for i in sentence.lower():
    if i in "aeiou":
        vowel+=1

    else:
        consonants=consonants+1

print(f"Vowels:{vowel}")
print(f"Consonants:{consonants}")


