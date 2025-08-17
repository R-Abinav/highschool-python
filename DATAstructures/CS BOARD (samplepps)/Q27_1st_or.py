#Write a function countVowel() in Python, which should read each character of a text file
#“myfile.txt” and then count and display the count of occurrence of vowels (including small cases
#and upper case).
#Example:
#If the file content is as follows:
#INDIA is my country. I live in India. India has many states.
#The countVowel() function should display the output as:
#Total number of vowels are : 20

f=open("myfile1.txt",'r')
k=f.read()
c1=0
c2=0
lvowels=['a','e','i','o','u']
uvowels=['A','E','I','O','U']
for i in k:
    if i in ['a','e','i','o','u']:
        c1+=1
    elif i in ['A','E','I','O','U']:
        c2+=1
        
print("Below are the counts of the stuff asked in question:")
print("Number of Lowercase vowels present in file",c1)
print("Number of Uppercase vowels present in file",c2)
print("The total number of vowels are :",c1+c2)
print("End of Programme!!")
