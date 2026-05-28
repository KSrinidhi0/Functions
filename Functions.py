#FUNCTIONS:
#A function is a block of organised, reusable code and that is used to perform a single or multiple task.
#Python gives in-bulit functions like print,u can make your own function also and these are called user define functions.
#function blocks begin with keyword "def" followed by the function name and parentheses

'''a=10
b=20
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)
a=100
b=200
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)'''

#Using function
'''def calculate(a,b):
    print("the sum is",a+b)
    print("the diff is",a-b)
    print("the product is",a*b)
    print("the int div is",a//b)
    print("the modulus is",a%b)
    print("the power is",a**b)
calculate(10,20)
calculate(100,200)
calculate(1000,2000)'''

'''def add(a,b):
 print(a+b)
add(4,5)'''

'''def add():
    a=int(input("a value"))
    b=int(input("b value"))
    print(a+b)
add()'''

'''def fullname():
    a=input("first name")
    b=input("last name")
    print((a+" "+b).title())
fullname()'''

#Task:
'''def add(a,b):
    print(a+b)
def sub(a,b):
    print(a-b)
def mul(a,b):
    print(a*b)
a=2
b=4
c = int(input("1.Add 2.Sub 3.Mul: "))
if c==1:
    add(a,b)
elif c==2:
    sub(a,b)
elif c==3:
    mul(a,b)'''

#multiple def
                         
'''a=int(input('A value: '))
b=int(input('B value: '))
c=int(input(select an option:
                        1.Add
                        2.Sub
                        3.Mul
                        ))
def add(a,b):
    print('The sum is:',a+b)
def sub(a,b):
    print('The diff is:',a-b)
def mul(a,b):
    print('The product is:',a*b)
if c==1:
    add(a,b)
elif c==2:
    sub(a,b)
elif c==3:
    mul(a,b)
else:
    print('invalid option')'''

#DIFFERENCE B/W PRINT AND RETURN:
#print-just shows the human user output in a console.
#return-terminates the function and gives back a value from the function.

'''def add(a,b):
 print(a+b)
add(2,4)

def add(a,b):
    return a+b
print(add(2,5))'''

'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    print(c)
    print(d)
    print(e)
cal(4,6)'''

'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    #return c
    #return d
    #return e
return c,d,e
print(cal(7,8))'''

#KEYWORD AND POSITIONAL ARGUMENTS:
'''def details(id,name,mailid):
    id=10
    name="nidhi"
    mailid="nidhi@codegnan.com"
    print(id,name,mailid)
details(id="id",name="name",mailid="mailid")'''

'''def Details(id,name,mailid):
    print(id,name,mailid)
Details(id="id",name="name",mailid="mailid")
Details(id=20,name="Nidhi",mailid="n@gmail.com")
Details(id=30,name="Ujwala",mailid="u@gmail.com")
Details(40,"Chandana","c@gmail.com")
Details("Bhanu","b@gmail.com",50)
Details(mailid="V@gmail.com",id=60,name="Varshitha")'''

#default arguments
'''def Grocery(item,price):
    print("item is %s" %item)
    print("price is %.2f" %price)
Grocery("Sugar",100)'''

'''def Grocery(item="rice",price=1500):
    print("item is %s" %item)
    print("price is %.2f" %price)
Grocery()'''

'''def Grocery(item,price=200):
    print("item is %s" %item)
    print("price is %.2f" %price)
Grocery("oil")'''

'''def Grocery(item="ghee",price):            #non-defined parameter doesnt follow defined parameter
    print("item is %s" %item)
    print("price is %.2f" %price)
Grocery(500)'''

#task
#Cake 
'''def Cake(price, quantity, cake="Chocolate"):
    print("Cake is %s" % cake)
    print("Price is %.2f" % price)
    print("Quantity is %d" % quantity)
Cake(500, 2)'''

'''def Cake(cake="Vanilla", price=0, quantity=1):
    print("Cake is %s" % cake)
    print("Price is %.2f" % price)
    print("Quantity is %d" % quantity)
Cake(price=750, quantity=3)'''

'''def Cake(cake, price, quantity):
    print("Cake is %s" % cake)
    print("Price is %.2f" % price)
    print("Quantity is %d" % quantity)
Cake("Red Velvet", 900, 1)'''

'''def cake(name, price=300, quantity=1):
    print("Cake name is %s" % name)
    print("Price is %.2f" % price)
    print("Quantity is %d" % quantity)

cake("Strawberry")'''

#Split Bill
'''def splitbill():
    a=int(input("enter the total no.of friends:"))
    b=int(input("enter the amount"))
    print("perhead bill is",b//a)
splitbill()'''

'''def splitbill():
    a=int(input("enter the total no.of friends:"))
    b=int(input("enter the amount"))
    c=b//a
    print("perhead bill is {}". format(c))
    print(f"the bill is {c}")
splitbill()'''

'''def splitbill():
    a=int(input("enter the total no.of friends:"))
    b=int(input("enter the amount"))
    print("perhead bill is {}". format(b//a))
    print(f"the bill is {b//a}")
splitbill()'''
    






















                        






