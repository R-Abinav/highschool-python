import mysql.connector
from mysql.connector import Error

try:
    connection=mysql.connector.connect(host='localhost',
                                       database='library',
                                       user='root',password='Abinav@1712')
    
    
    cursor = connection.cursor(buffered=True)
    def admin_book_allo(bname,uname,bid):
        
        l=(bid,)
        cursor.execute("select copies from book where    bid like  %s ",l)
        for z in cursor:
         if (z[0]<=0):
           print(bname + " with "+ bid + " is on circulation")
         else:  
           cursor.execute("select copies from book where bid like %s ",l)
           for y in cursor:
            print(bname + "with" + bid +" is borrowed by " + uname)
           
        print("remaining copies:")
        cursor.execute("update book set copies=copies-1 where bid like %s",l)
        cursor.execute("select copies from book where bid like %s",l)
        
        for y in cursor:
            if(y[0]<0):
               cursor.execute("update book set copies=0 where bid like %s",l)
               connection.commit()
            cursor.execute("select copies from book where bid like %s",l)   
            for z in cursor:
                 k=' '.join(map(str,z))
                 print(k)
                
      
        
    def stud_menu(uname):            
            print("------------------")
            print(" student menu")
            print(" ")
            print ("1. lend a book ")
            print ("2. quit")
            

            while 1:
                op=input("Enter ur option:")
                if (op=="1"):
                  bname=input("enter the book name to lend:")
                  l=(bname,)
                  cursor.execute("select count(*) from book where regexp_like(bname,%s)",l)
                  l2=cursor.fetchall()
                  
                  
                  for x in l2:
                   if cursor.rowcount>=1:
                       print("book found")
                       cursor.execute("select * from book where regexp_like(bname,%s)",l)
                       print("bname bid auth copies")                           
                       print(".....................")
                       for y in cursor:
                            k=' '.join(map(str,y))
                            print(k)
                    
                       
                       op1=input("do u want to lend:")
                       if(op1=="y"):  
                        
                          bid=input("enter the correct bid:")
                          admin_book_allo(bname,uname,bid)
                       elif cursor.rowcount==1:
                         admin_book_allo(bname,uname,bid)
                          
                          
                   else:
                       print("book not found")
                elif (op=="2"):
                 print("log out from student login")   
                 break;
                else:
                    print("Invalid option")

           
    def admin_menu():
         
        print("------------------")
        print(" Admin menu")
        print(" ")
        print ("1. Add a new book ")
        print ("2. Add a new student membership")
        print("3. display the membership")
        print("4.Display books ")
        print( "5. quit")
        while 1:
                    op=input("Enter option ---   :")
                    if (op=="1"):
                        print("enter the book details to be added to the library: ")
                        bname=input("enter the book name: ")
                        bid=input("enter the bid: ")
                        auth_name=input("enter the author name: ")
                        copy=input("enter no of copies: ")
                        l1=(bname,bid,auth_name,copy)
                       
                        cursor.execute("insert into book (bname,bid,auth_name,copies) values (%s,%s,%s,%s)",l1)
                        print("new book added")
                        connection.commit()
                    elif(op=="2"):
                        print("enter the student details to be added for new membership ")
                        uname=input("enter the student name: ")
                        pwd=input("enter the pwd: ")
                        l1=(uname,pwd)
                       
                        cursor.execute("insert into user_auth (uname,pwd,privilege) values (%s,%s,'student')",l1)
                        print("New student membership added")
                        connection.commit()
                    
                    elif (op=="3"):
                        cursor.execute("select uname from user_auth where privilege='student'")
                        l3=cursor.fetchall()
                        print("library members are")
                        print()
                        for j in l3:
                            k=' '.join(map(str,j))
                            print(k)
                    elif(op=="4"):
                        cursor.execute("select * from book")
                        t=cursor.fetchall()
                        print(" books in the library")
                        print("book name||" +" bid || " + "author_name ||" + " copies ||")
                        print("...........................................................")
                        
                        
                        for i in t:
                            s=' '.join (map(str,i))
                            
                            print(s)
                            
          
                    
                        
                    else:
                        if(op=="5"):       
                         print("Admin log out")
                         
                         break;
                        else:
                         print("invalid option")
                         break;
       
       
    
    def admin_identify():
        uname=input("enter user_name: ")
        pwd=input("enter pwd: ")
        l=(uname,pwd)
        cursor.execute("select count(*) from user_auth where uname=%s and pwd=%s and privilege='admin'",l)
        l1=cursor.fetchall()
        
        for x in l1:
                if x[0] >= 1:
                # print(x)   
                 print("Admin authorised")
                 admin_menu()
                else :
                 print("not authorised admin")
                 break;
        
                
    def student_identify():
            uname=input("enter user_name: ")
            pwd=input("enter pwd: ")
            l=(uname,pwd)
            cursor.execute("select count(*) from user_auth where uname=%s and pwd=%s and privilege='student' ",l)
            l1=cursor.fetchall()
            for x in l1:
                if x[0] >=1:
                 print("student authorised")
                 stud_menu(uname)                          
                else:
                 print("student not authorised ")
                 break;

                
    print("Library Management system ::Main Menu")
    print("------------------------- ")
    print("1.Admin")
    print("2.student login")
    print("3.logout")
    while 1:
        option =input("Enter ur option for login:")
        if (option=="1"):
            print("Admin login")
            admin_identify()
              
                 
        elif(option=="2"):
            
            print("student login")
            student_identify()
        
        else:
           print("log out from main menu")
           break;    
           
    connection.commit()
    cursor.close()

except mysql.connector.Error as error:
    print("Failed to connect to library database  {}".format(error))

finally:
    if connection.is_connected():
        connection.close()
        print("MySQL connection is closed")
    
   
