def ReadFile():
    s=open("Friends.txt",'r')
    L=s.readlines()
    for i in L:
        for j in i:
            for o in j:
                if o[0]=="N":
                  print(i)
    

ReadFile()
#L=[["Abinav","1223","@em"],["Nithya","12323","@em"]]
#for i in L:
 #   for j in i:
  #      for o in j:
   #         if o[0]=="N":
    #            print(i)
