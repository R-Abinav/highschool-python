a = int(input("How many books would you like to enter : "))
books = {}
for i in range(1,a+1):
 bookInput = input("Enter name and price of book : ")
 books[str(bookInput.split(' ')[0])] = str(bookInput.split(' ')[1])

print("Books with price under 200 are listed below :")
for key,value in books.items():
 if int(value) <= 200 :
   print(f"{key} {value}")
