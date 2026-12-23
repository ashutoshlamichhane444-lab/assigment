bad_chars = [';', ':', '!', '*']

text = "py;th* o:n ! ;py * t*h:o !n"

for i in bad_chars:
    text = text.replace(i, "")

print(text)