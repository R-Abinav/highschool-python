#program for calculating GCD AND LCM
from audioop import maxpp


def LCM(x, y):
   if x > y:
       max = x
   else:
       max = y

   while(True):
       if((max % x == 0) and (max % y == 0)):
           lcm = max
           break
       max += 1

   return lcm
#main
num1 = int(input("Enter your 1st number:"))
num2 = int(input("Enter your 2nd number:"))
print("The L.C.M. is", LCM(num1, num2))
 
def GCD(a, b):
    if(b == 0):
        return a
    else:
        return GCD(b, a % b)

#main
num1 = int(input("Enter your 1st number:"))
num2 = int(input("Enter your 2nd number:"))
print("The L.C.M. is", LCM(num1, num2))
print("The G.C.D. is", GCD(num1, num2))