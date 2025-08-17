def read_AND_display():
    f=open("story.txt",'r')
    g=f.readlines()
    for i in g:
        for j in i:
            if j[0] == "A":
                print(i)
    print("End of Program")

#main
read_AND_display()
