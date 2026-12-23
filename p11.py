# 11.  Write a for loop to find the
#  sum of even and odd numbers separately in a range from 1 to 100.
even=0
odd=0
for i in range(1,100):
    if i%2==0:
        even=even+i
      

    else:
        odd=odd+i


print(f"Sum of all even :{even}")
print(f"Sum of all odd : {odd}")