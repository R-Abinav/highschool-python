    
def StoreFile():
    file=open("Friends.txt",'w')
    file.writelines(StrL)
    file.close()


def ReadFile():
    s=open("Friends.txt",'r')
    k=s.read()
    for i in k:
            for j in i:
                for o in j:
                   if o[0] == "N" or o[0]=="n":
                     print(j)



#main
L=[]
k=0 
while k==0:
       Fname=input("enter the name of frnd:")
       Fno=input("Enter the phone number:")
       FeID=input("Enter the email id:")
       L.append([Fname,Fno,FeID])
       k=int(input("Enter 0 if you want to continue/ 1 to discontinue:"))
StrL=str(L)
print("The list you created is:",L)
StoreFile()
ReadFile()
