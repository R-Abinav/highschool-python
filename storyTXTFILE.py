def countMeMy():
    file=open("Story.txt")
    content=file.read()
    result=content.split()
    count=0
    for i in result:
        if i == "Me" or i == "My":
            count+=1
    file.close()        
    return count

print(countMeMy())
