# 3. Given a list of (roll, score) tuples in logs, 
# iterate over the records using tuple unpacking an
# d print only the scores that are 16 or higher.

# logs = [('R01', 15), ('R02', 18)]


logs = [('R01', 15), ('R02', 18)]

for roll, score in logs:
    if score >= 16:
        print(score)