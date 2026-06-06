#type conversion
#four types
#1.int()
# 2.float()
# 3.str()
# 4.bool()
# 
# False,0,0.0,"",[],{},() every other thing is true 

#formated string
# name="shubh"
# age=20

# print("hello my name is",name,"and my age is",age)
# print(f"hello my name is {name} and my age is {age}")

#first right hand side thing is exicuted and then it is stored in lhs varibale
#default datatype of a input() is str

# age = int(input("Enter your age-"))
# name = input("Enter your name-")
# print(f"my name is {name} and my age is {age}")

# print(99//10)convert result to int
# **  base**power

# take input of rate,time,p and calculate the SI

# r=float(input("Enter the rate-"))
# t=float(input("Enter the time-"))
# p=int(input("Enter the principle-"))

# SI=r*t*p/100

# print(f"simple instrest is {SI}")

#compound intrest
r=float(input("Enter the rate-"))
t=float(input("Enter the time-"))
p=int(input("Enter the principle-"))

CI= (p*(1+(r/100))**t)-p

print(f"compuund intrest is {CI}")


