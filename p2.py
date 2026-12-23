#  Write a Python program to count the frequency of each ticker symbol in a list
# using a dictionary. Use dict.get() with a 
# default value so missing keys start at 0, then print the resulting frequency dictionary. 

tickers = ["AAPL", "TSLA", "AAPL", "GOOG", "TSLA"]

count = {}

# for i in tickers:
#     if count.get(i):
#         count[i] += 1
#     else:
#         count[i] = 1

# print(count)


tickers = ["AAPL", "TSLA", "AAPL", "GOOG", "TSLA"]

count = {}

for i in tickers:
    count[i] = count.get(i, 0) + 1

print(count)

std_records = {'name':'ram','age':20,'salary':40000}  
result = std_records.get('gender','gender not available')
print(result)
std_records['salary'] = 500000
print(std_records)