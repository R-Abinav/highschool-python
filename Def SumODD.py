def sum_odd(min,max):
    a=0
    for i in range(min,max): 
       if i%2!=0: 
         a+=i 
    return a
#main
min=int(input("Enter the min range:"))
max=int(input("Enter the max range:"))
sum1=sum_odd(min,max)
print(f"The sum of odd number in the given range {min} to {max} is:",sum1)