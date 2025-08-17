#Program to accept the strings which contains all vowels
str1=input("Enter a string:")
vowels=["a","e","i","o","u"]
s=str1.lower()
for t in s:
    if t in vowels:
        vowels.remove(t)
if len(vowels)==0:
    print("Valid String is given!")
else:
    print("Invalid string")
    print("Given string is missing these vowels given below:")
    print(vowels)
    




