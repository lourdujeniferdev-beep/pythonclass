##a=10
##b=20
##print(a+b)
##
##x = 20
##y = 5
##z = 10
##
##if x > y:
##    print("x is greater than y")
##elif y < z:
##    print("y is less than z")
##
##x = 20
##y = 10
##z = 5
##
##if x > y > z:
##    print("x is greatest")
##elif x < y < z:
##    print("x is smallest")
##
##
##score = 75
##
##if score >= 90:
##  print("Grade: A")
##elif score >= 80:
##  print("Grade: B")
##elif score >= 70:
##  print("Grade: C")
##elif score >= 60:
##  print("Grade: D")
##
##A=10
##B=3
##print(A**B)
##print(A%B)
##print(A//B)
##print(A+B)
##print(A-B)
##print(A/B)
##print(A*B)

##a=20
##b=30
##print(a>b)
##print(a>=b)
##print(a<b)
##print(a<=b)
##print(a==b)
##print(a!=b)


##  
##X=10
##X += 5
##print(x)
##
##name=input("name is:")
##age=int(input("age is:"))
##print(name)
##print(age)
##
##s="helloworld"
##c=0
##for i in s:
##     c+=1
##
##     print(c)
##
##
##start=int(input("enter start:"))
##end=int(input("enter end:"))
##
##for i in range(start,end+1):
##     if i % 2==0:
##        print(i)
##
##s="helloworld"
##        
##for i in range(len(s)-1,-1,-1):
##    print(s[i])
##
##s="hello"
##v=""
##
##for i in range(len(s)-1,-1,-1):
##    v += s[i]
##    print(v)
##
##
##
##n = int(input("enter the number:"))
##f=1
##for i in range(1,n+1):
##    f=f*i
##    print(f)
##
##student = {"name": "Jenifer", "age": 20}
##
##for key in student:
##    print(key)
##
##    
##for i in range(1, 6):
##    if i == 4:
##        break
##    print(i)     
##    
##for i in range(1, 6):
##    if i == 3:
##        continue
##    print(i)
##
##for i in range(3):
##    print(i)
##else:
##    print("Loop completed")
## 
##for i in "banana":
##   print(i)
##
##name =["jeni","beni girl beni","lourdu","jenifer","beni"]
##for i in name:
##     print(i)
##     if i == "lourdu":
##         break
##       
##
##a= 30
##b=25
##
##if a >=50 and b <= 30:
##    print(' its ok')
##else:
##    print(' its wrong')
##     
##     
##for i in range(3):
##   for j in range(3):
##      print(i,j)
##for i in range(5):
##   for j in range(i+1):
##      print("@ ",end="")
##   print()
##
##n=5
##
##for i in  range(5):
##   for j in range(n-i):
##      print("$ ",end="")
##   print()   
##
##a= -10
##print(abs(a))
##print(pow(2,4))
##print(divmod(10,3))
##print(bin(7))
##
##n=int(input("enter number:"))
##
##for i in range(n):
##    for j in range(n-i):
##        print("$ ",end="")
##    print()
##
##for i in range(1,8):
##    print(i)
##    
##for i in range(1,9):
##    if i==5:
##        break
##    print(i)
##
##n=5
##for i in range(n):
##    for s in range(i):
##        print("  ",end="")
##
##    for j in range(n-i):
##        print("$ ",end="")
##    print()    
##n=5
##for i in range(n):
##     for j in range(n):
##         if j<i:
##             print(" " ,end="")
##         else:
##             print("*",end="")
##     print()
##
##a=10
##
##print(sum([1,2,3,4,5]))
##
##num=list(range(1,6))
##print(num)
##
##
##x="HELLO"
##print(x.lower())
##
##x="hello"
##print(x.upper())
##
##x="this is jenifer"
##print(x.title())
##
##x="this is jenifer.i want lear more"
##print(x.capitalize())
##
##x="this is jenifer"
##print(x.replace("jenifer","beni"))
##          
##      
##x=["hello","python"]
##print(' '.join(x))
##
##name="jenifer"
##age=24
##print(f"my name is {name} and i am {age} years old.")
##
## 
##n=5
##for i in range(n):
##    for s in range(i):
##        print(" ",end=" ")
##    for j in range(2%n-1-i):
##        print("* ",end="")
##    print()
##
##for i in range(n):
##    for j in range(i+n):
##        if j< n-i-1:
##            print(" ",end=" ")
##        else:
##            print("* ",end="")
##    print()        
##
##
##
##
##
##n=5
##
##for i in range(n):
##    if(i<0):
##        k=-i
##    else:
##        k=i
##    for s in range(n-k):
##        print("* ",end=" ")
##    for j in range(k+1):
##        print(" ",end="")
##    print()
##    
##  
##
##
##
##
##n=5
##for i in range(-n+1,n):
##    if i < 0:
##        k= -i
##    else:
##        k= i
##    for s in range(n-k):
##         print(" ",end="")
##    for j in range(k+1):
##         print("* ",end="")
##    print()
##
##n=5
##for i in range(n):
##    for j in range(i+1):
##        print("* ",end=" ")
##    print()
##    
##
##n=5
##for i in range(1,n+1):
##    for j in range(i):
##        print(i,end=" ")
##    print()
##
##n=5
##for i in range(1,n+1):
##    for j in range(i,n+1):
##        print(i,end=" ")
##    print()
##
##for i in range(1,n+1):
##    for j in range(1,n+1):
##        print(j,end=" ")
##    n-=1
##    print()

##n=7
##
##for i in range(1,n+1):
##    for j in range(i,n+1):
##        print(" ",end="")
##    for j in range(n-i):
##        print("* ",end="")
##    print()

##i=1
##while i<=5:
##    print(i)
##    i+=1
##    
##
##i=0
##while i<=10:
##    i+=1
##    if i ==6:
##        continue
## 
##    print(i)
##
##i=0
##while i<=10:
##    if i==7:
##        break
##    i+=1
##    print(i)

##fruits=['apple','banana','grape']
##print(fruits[-1])
##
##def display():
##    print("hello world")
##
##display()
##
##def factorial(n):
##    if n == 1:
##        return 1
##    return n * factorial(n - 1)
##
##print(factorial(5))



##def greet(name):
##    print("hello",name)
##greet("jenifer")    
##
##def add(a,b):
##    return a+b
##result=add(5,3)
##print(result)

##
##def add_funct(name,lst=[]):
##    lst.append(name)
##    return lst
##print(add_funct("ram"))
##print(add_funct("raj"))
##print(add_funct("joe"))
                

##def factorial(n):
##    if n < 1:
##        return 1
##    else:
##       return  n* factorial(n-1)
##
##print(factorial(5))


##def display():
##    yield 10
##    yield 20
##    yield 30
##
##s= display()
##print(next(s))
##print(next(s))
##print(next(s))
##print(next(s))

##def multiplier(n):
##    def multiply(x):
##        return x * n
##    return multiply
##
##double = multiplier(2)
##triple = multiplier(3)
##
##print(double(5))
##print(triple(5))

##def even_numbers(lst):
##    result = []
##    for i in lst:
##        if i % 2 == 0:
##            result.append(i)
##    return result
##
##print(even_numbers([1,2,3,4,5,6]))
        

##name=["jeni", "beni","reena"]
##name.append("jenifer")
##print(name)


##name=[]
##name.append("jeni")
##name.append(5)
##name.append(34.8)
##print(name)

##a= [1,3,5,8]
##b=["jemni","jefrin","leena","lisa"]
##a.append(b)
##print(a)
            
##a=10
##print(a)
##
##b=20
##sum=a+b
##print("sum:",sum)

##num=int(input("enter a number:"))
##if num % 2== 0:
##        print("even number")
##else:
##    print("odd number")
##    
        
##num=int(input("enter a number:"))
##
##if num % 2==0:
##    print("even number")
##else:
##    print("odd number")
    
##a= 50
##b= 358
##
##if a > b:
##    print("a is greater then b")
##else:
##    print(" b is greater then a")
    
##
##for i in range(1,7):
##    print(i)


####Random Module
####regular expression
####login passwod
####date time module
####timedelta

##from datetime import datetime
##now =datetime.now()
##
##print("current time",now)


##from datetime import date
##now = date.today()
##print("current date", now)
##
##from datetime import datetime
##now =datetime.now()
##
##print("current year",now.year)
##
##from datetime import datetime
##now =datetime.now()
##
##print("current month",now.month)
##
##print("current time",now .strftime("%S:%M:%I"))

##inheritance
##type of inheritance



##class A:
##    def display():
##        print("class -A")
##
##class B:
##     def display():
##        print("class -B")
##class C:
##     def display():
##        print("class -C")
##class D(B,A,C):
##     def display():
##        print("class -D")
##
##d=D()
##D.display()
##print(D.mro())



##polymorphism


##class Shopping:
##
##    def bill(self, price, quantity=1):
##        total = price * quantity
##        print("Total Bill:", total)
##
##s = Shopping()
##
##        # one item
##s.bill(500, 3)     # three items        
        
        

    

class Number:
    def __init__(self,value):
        self.value=value

    def __sub__(self,othervalue):
         return self.value / othervalue . value

j =   Number( 10)
k = Number( 20)

print( j - k)



class Number:
    def __init__(self,x):
        self.x = x

    def __mul__(self,y):
         return self.x - y .x

j =   Number( 40)
k = Number( 75)

print( j * k)



import mulriprocessing
import time


def display1():
    for i in range(5):
        print("hello")
        time.sleep(1)


def display2():
    for i in range(5):
        print("world")
        time.sleep(1)

if __name__="__main__ "       
        
p1 = multiprocessing.Process(target=display1)
p2 = multiprocessing.Process(target=display2)


p1.start()
p2.start()

        
        








