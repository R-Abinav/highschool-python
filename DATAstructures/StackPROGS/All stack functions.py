#Program to create a stack and do the following operations:
#1.Insert/Delete elements (glasses)
#2.Check if stack is empty
#3.Find the number of elements in the stack 
#4.Read the topmost element in the stack 

#PROGRAM :
#Creating a function to check whether the stack is empty or not
def isEmpty(glassStack):
    if len(glassStack)==0:
        return True
    else:
        return False
#A function named opPush to insert elements in stack.This function has two parameters;(1).The name of the stack the element has to be 
#inserted.(2).And the element that needs to be inserted
#As the element has to added to the topmost place of the stack we shall use the built in function append() of list to add an element to 
#the stack.
def opPush(glassStack,element):
    glassStack.append(element)
#A function named size to read the number of elements in our stack
def size(glassStack):
    return len(glassStack)
#A function named TOP to read the most recent element in stack
def top(glassStack):
    if isEmpty(glassStack):
        print("Stack is empty")
        return None
    else:
        x=len(glassStack)
        element=glassStack[x-1] 
        return element
#A function named opPop to delete the topmost element
def opPop(glassStack):
    if isEmpty(glassStack):
        print("Underflow")
        return None
    else:
        return(glassStack.pop())
#A function named display to show contents of stack
def display(glassStack):
    x=len(glassStack)
    print("Elements in our stack are:")
    for i in range(x-1,-1,-1):
        print(glassStack[i])

#main
glassStack=list()              #Creating empty stack
element='glass1'               #Adding elements to stack
opPush(glassStack,element)
element='glass2'
opPush(glassStack,element)
print("Current Size of stack:",size(glassStack))

element =opPop(glassStack)
print("Popped element is:",element)

element='glass3'
opPush(glassStack,element)

print("The topmost element is:",top(glassStack))

display(glassStack)





 