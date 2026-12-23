# 7. write a program that iterates through the list of chapter page counts [45, 30, 50, 40] and 
# (starting the count at 1) to print a message for each chapter in the format:
# 'Chapter [Number] has [Pages] pages.'. Include the header 'Book Chapter Summary '.



pages = [45, 30, 50, 40]
print("Book Chapter Summary")

for number, page in enumerate(pages, 1):
    print(f"Chapter {number} has {page} pages.")