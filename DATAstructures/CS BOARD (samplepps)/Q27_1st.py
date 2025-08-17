#Write a function countINDIA() which read a text file ‘myfile.txt’ and print the frequency
#of the words ‘India’ in it (ignoring case of the word).
#Example: If the file content is as follows:
#INDIA is my country. I live in India. India has many states.
#The countIndia() function should display the output as:
#Frequency of India is 3
def countIndia():
    file1=open("myfile.txt","r")
    k=file1.read()
    L=k.split()
    file1.close()
    count=0
    for i in L:
        if i in ["India","INDIA"]:
            count +=1
    print("Frequency of India is:",count)

def readfile():
    file1=open("myfile.txt","r")
    k=file1.readlines()
    file1.close()
    for i in k:
        print(i)
    
#main
countIndia()
readfile()

               
