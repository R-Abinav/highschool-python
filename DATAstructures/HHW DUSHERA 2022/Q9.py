list1 =[] 
list2 =[]
print("Make sure you no of elements in list1 is equal to number of elements in list2")
n1=int(input("Enter the number of elements you want to add in list1:")) 
n2=int(input("Enter the number of elements you want to add in list2:"))
for i in range(n1):
    x=int(input("Enter your elements (List1):"))
    list1.append(x) 
for j in range(n2):
    y=int(input("Enter your elements (List2):"))
    list2.append(y)
print ("List1 is:",list1)
print ("List2 is:",list2)
for b in range(0,len(list1)):
    s = list1[b] + list2[b]
print("The sum of indvidual elements of each list is:",s)

