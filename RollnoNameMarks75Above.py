a = int(input("Enter number of students : "))
data = {}
for i in range(1,a+1):
 name = input(f"Enter name of {i} Student : ")
 roll = int(input(f"Enter roll number of {i} Student : "))
 marks = int(input(f"Enter marks of {i} student in % :"))
 data[name] = [roll , marks]
print("List of students with more than 75% : ")
for key,value in data.items():
 if value[1] >= 75 :
   print(f"\t{key} with roll number {value[0]} scored {value[1]}.")