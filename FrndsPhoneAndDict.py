a = int(input("How many friends would you like to enter :"))
contacts = {}
for i in range(1 , a+1):
  name = input("Enter name of friend : ")
  phone = int(input("Enter phone number of friend :"))
  contacts[name] = phone
print(contacts)