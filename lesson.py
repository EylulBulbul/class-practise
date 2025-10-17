firstname = "Eylul"
lastname = "bulbul"
fullname = firstname +" "+ lastname
print("Hello " + fullname)
age = 19
age = age + 1
print("Your age is: "+str(age))
height = 250.5
print("Your height is: "+str(height)+"cm")
human = True
print("Are you a human: "+str(human))
name = "Eylul"
age = 19
kind = True 
print(name)
print(age)
print(kind)
name, age, kind = "Eylul", 19, True
print(name)
print(age)
print(kind)
A = B = C = D = 30
print(A)
print(B)
print(C)
print(D)
name = "eylul"
print(len(name))
print(name.find("u"))
print(name.capitalize())
print(name.upper())
print(name.lower())
print(name.isdigit())
print(name.isalpha())
print(name.count("l"))
print(name.replace("e","u"))
print(name*3)
x=1
y=2.0
z="3"
print(x)
print(y)
print(z)
x=1
y=2.0
z="3"
print(x)
print(int(y))
print(z)
y=2.0
y=int(y)
print(y)
z="3"
print(z*3)
z="3"
z=int(z)
print(z*3)
x=1
x=float(x)
print(x)
z="3"
z=float(z)
print(z)
print(z*3)
x=1
print("x is: "+str(x))
name = input("what is your name?: ")
print("Hello "+name)
height = float(input("How tall are you?: "))
age = int(input("How old are you: "))
age = age + 1
print("Hello "+name)
print("You are "+str(age)+" years old")
print("You are "+str(height)+"m tall")
pi = -3.14
x=1
y=2
z=3
print(round(pi))
print(abs(pi))
print(pow(pi,3))
print(max(x,y,z,pi))
print(min(x,y,z,pi))
name= "Azra Eylul"
firstname= name [0:5]
lastname= name[4:10]
print(firstname)
print(lastname)
funkyname= name[0:10:1]
print(funkyname)
reversedname= name[::-1]
print(reversedname)
website1= "http://google.com"
website2= "http://wikipedia.com"
slice= slice(7,-4)
print(website1[slice])
print(website2[slice])
age= int(input("How old are you?: "))
if age == 100:
    print("You are a century old!")
elif age >= 18:
    print("You are an adult!")
elif age < 0:
    print("You haven't been born yet!")
else:
    print("You are a child!")
temp= int(input(" What is the temparature outside?: "))
if temp >=0 and temp <=30: 
    print("The temparature is good today!")
    print("Go outside!")
elif temp < 0 or temp >30:
    print("The temparature is bad today!")
    print("Stay outside!")
a = int(input("Number1: "))
b = int(input("Number2: "))
sum = (a + b)
print(sum)
c = ""
while len(c) == 0:
    c = input("Try Again: ")

d = None
while not d:
    d = input("Try Again: ")


