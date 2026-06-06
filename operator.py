#comparision operators
# (==,!=,<,>,<=,>=)
# print(20!=20.1)

#logoical operator
# and,or,not
# and-all the cond must be true to get result 
# or-any one of the cond true is inuff for getting result true
#if one condn is true in 'or' operator we do not need to cheak the other the condn the result is true only. 
#read multiple condn from left
#not-change true to false and vise versa

# print(not bool("hello") or 45!=40)-->true

#Assignment operator
#+=,-=,*=,/=,//=,**=  shorthand operator


#if else elif
#5 space indentation


# age=int(input("enter your age-"))
# if age>18:
#     print("you can vote")
# else:
#     print("you cannot vote")    



# n1=int(input("ENter the number-"))
# n2=int(input("ENter the number-"))

# if n1>n2:
#     print(n1,"is greater than",n2)
    
# elif n2>n1:
#     print(n2,"is greater than",n1)
# else:
#     print("both are same")    


# gen=input("Enter the gender(M/F)-")

# if gen=="M" or gen=="m":
#     print("good evening sir")
# else:
#     print("good evening mam")    
#charecter are compared using their unicode

#string are compared sequently using their unicode
# print("abc"<"xyz")#first a is compared to x

# n=int(input("Enter the numbers-"))

# if n%2==0:
#     print(f"{n} is a even number")
# else:
#     print(f"{n} is a odd number")    



# name=input("enter your name")
# age=int(input("enter your age-"))

# if age>=18:
#     print(f"hello {name} you are a valid voter")

# else:
#     print(f"hello {name} you cannot vote")    
#     print(f"you can vote after {18-age} years")


# year=int(input("Enter the year"))

# if (year%4==0 and year%100 !=0 ) or (year%400==0):
#     print("this is leap year")
# else:
#     print("not a leap year")    


# -5-10=cold
# 11-25 plesent
# 26-40 hot
#41-60 very hot

# temp=float(input("Enter the temp-"))

# if temp>=-5 and temp<=10:
#     print("Freezing cold")
# elif temp>=11 and temp<=25:
#     print("plesant")
# elif temp>=26 and temp<=40:
#     print("hot") 
# elif temp>=41 and temp<=60:
#     print("very hot") 


# a=int(input("enter the number"))
# b=int(input("enter the number"))
# c=int(input("enter the number"))

# if a==b==c:
#     print("all are equal")
# elif a==b or b==c or c==a:
#     print("two are equal")
# else:
#     print("all are unequal")


# char=input("give me a alphabet-")

# if char in "AEIOUaeiou":
#     print("vowel")
# else:
#     print("conconent")    

# if char=="a" or char=="e" or char=="i" or char=="o" or char=="u":
#     print("this is a vowel")
# else:
#     print("this is consonent")   


# n=float(input("Enter the number- "))
# print(f"{n:.2f}")


n=int(input("Enter the number-"))
while(n>0):
    rem=n%10
    print(rem,end='')
    n=n//10





