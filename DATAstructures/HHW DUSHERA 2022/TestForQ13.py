
test_list = ['Akash', 'Nikhil', 'Manjeet', 'akshat']
 
# initializing check letter
check = 'A'
 
# printing original list
print("The original list : " + str(test_list))
 
# Words starting with specific letter
res=[]
for i in test_list:
    if(i.find(check)==0 or i.find(check.lower())==0):
        res.append(i)
# print result
print("The list of matching first letter : " + str(res))