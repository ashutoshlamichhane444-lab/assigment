# 12. Given list is lst=[1,2,3,4] but print 1 and 4 only 

# print(list[0])
# print(list[1])

lst = [1, 2, 3, 4]
for i in lst:
    if i == 1 or i == 4:
        print(i)