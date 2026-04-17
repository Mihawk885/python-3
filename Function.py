#creating a simple function
'''''
def myFunction ():
    print("Hello this is aryan timalsena")

myFunction()'''

#using parameters in function 
'''def greet(name):
    print("Hello",name,"How are you?")
greet("Aryan")
greet("Mihawk")'''


#function with return value
'''''
def add(a,b):
    return(a+b)

result = add(10,20)
print(result)'''

#function to print name
'''''
def name():
    print("aryan")
name()'''

 #positive or negative number
''''
def check(num):
    if num %2==0:
        return "even"
    else:
       return "odd"
enter=int(input("Enter the number"))
result=check(enter)
print(result)'''

#grade using function
def result(marks):
 if marks>= 90:
   return "A"
 elif marks >= 80:
   return "B"
 else :
   return "fail"
 
enter=int(input("Enter the marks: "))
print(result(enter))


