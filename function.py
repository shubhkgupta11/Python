#function
# syntax--
# def function_name():
    #code
#parmetar are created when creating a function
#argument are passed in function call
#argument can be of any type



# def greet():
#     print("hello world")

# greet()#function call
# greet()
# greet()
# greet()



# def name():
#     n=input("Ente your name-")
#     print(f"hello {n}!")
# name()



# def name(n): #parametar
#     print(f"hello {n}!")
# name("shubh") #argument



#print greatest btw 2 variable
# a=int(input("Enter the number-"))
# b=int(input("Enter the number-"))

# if a>b:
#     print(f"{a} is greatest")
# elif b>a:
#     print(f"{b} is greatest")    


# def greatest():
#     a=int(input("Enter the number-"))
#     b=int(input("Enter the number-"))

#     if a>b:
#         print(f"{a} is greatest")
#     elif b>a:
#         print(f"{b} is greatest")
#     else:
#         print("they are equal")      
# greatest()



# def palindrome():
#     n = input("Enter the string-")
#     rev = n[::-1]

#     if n == rev:
#         print("palindrome")
#     else:
#         print("not a palindrome")    
# palindrome()




# def add():
#     a = 10
#     b = 20
#     # print(a+b)
#     return a + b # reteun ma jo bhi ata hai bo function ka a pass a jate hai

# print(add())


# def add(a,b):
#     return a+b
# print(add(2,3))
# print(add(5,8))



# def greet():
#     return "hello"

# def add():
#     print(greet())
#     a = 10
#     b = 20
#     return a + b

# print(add())


# def add(a,b):  #a,b are local variable
#     return a + b

# a=add(5,5)
# print(a)



#Type hinting
#phala sa btana ki argument ka data type kya hona chaiye
#syntax--
# (variable : type)

# def add(a : int,b : int):
#     return a + b
# print(add(10,20))
# print(add(10.5,10.8)) #apan dorsa type bhi pass kar sakte error nhi dega bss hint da raha ye pass karo


# #default parameters
# def add(a,b=0):
#     return a+b
# print(add(2,4))
# print(add(2)) # ab ye default value use karega b ki



#accept an parameter named as n and print factorial of n

def fac(n):
    if n == 1:
        return 1
    return n * fac(n-1)
def fac1(n):
    fact = 1
    for i in range(1,n+1):
        fact *= i #shorthand operator
    return fact 

print(fac1(6))   
print(fac(6))


   

    

    














