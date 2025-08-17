num=int(input("Enter Any number:"))
thousands = num // 1000
hundreds = (num % 1000) // 100
tens = (num % 100) // 10
ones = (num % 10)
print("Thousands part is:",thousands)
print("Hundreds part is:",hundreds)
print("Tens part is:",tens)
print("Ones part is:",ones)
