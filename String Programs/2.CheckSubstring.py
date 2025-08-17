#A python program to check if a given substring is present in a given string
str1 = input("Enter a string:")
sub_str1 = input("Enter the substring:")
if sub_str1 in str1:
    s=sub_str1[0]
    g=sub_str1[-1]
    for t in str1:
        if t==s:
            v=str1.index(t)
        elif t==g:
            b=str1.index(t)
    print("Yes, the given substring is present in the string!")
    print("The substring is from index:",v,"to index:",b)
else:
    print("No,the given substring is not present in the string!")

#Another Way of approach using LOOPS (FOR LOOP)
'''str1 = input("Enter a string:")
sub_str1 = input("Enter the substring:")
L=[]
if sub_str1 in str1:
    for t in str1:
        for l in sub_str1:
            if l==t:
                v=str1.index(t)
                L.append(v)
    print("Yes the substring is present!")
    print("In indices:",L)
else:
    print("Substring is not present in the given string!")'''