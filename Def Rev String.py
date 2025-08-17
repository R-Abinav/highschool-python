def rev(String): 
    str1=String[::-1]
    return str1
#main
String = input("Enter any string:")
print(f"The orginal string is:",String)
RevString = rev(String)
print(f"The reversed string is:",RevString)