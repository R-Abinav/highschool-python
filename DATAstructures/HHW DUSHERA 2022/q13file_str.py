f=open("phone1.txt","w")
n=int(input("Enter how many friends you want to store:"))
for i in range(n):
    name=input("enter name:")
    ph=input("enter contact:")
    email=input("enter email:")
    s= name +" "+ ph+ " " + email + "\n"
    f.write(s)
f.close()
s=open("phone1.txt","r")
L=s.read()
s.close()
for i in L:
    print(i)