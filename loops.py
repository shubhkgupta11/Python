#2 types of loop
#for loop and while loop
#for loop-when we want to perform task for specific count
#while loop-do task untill the condn is true no specific count

#range(start,stop,step) 
# stop value is excluded,
# default value of start is 0


# a= range(50,121,1)

# b=range(-10,31,1)

# c=range(10,-21,-1)

# d=range(-50,-19,1)

# e=range(100,-1,-1)

# f=range(7,71,7)

# n=int(input("Enter the number-"))

# for i in range(n,n*10+1,n):
#     print(i)

# for i in range(11):#here this is stop value 0-10
#     print(i)

# for i in range(1,11):
#     if i==3:
#         break
#     print(i)

# for i in range(1,11):
#     if i==3:
#         continue
#     print(i)


#else-if break exicute ho gaya else run nhi hoga ,break nhi chal to else chalega

# for i in range(1,11):
#     if i==30:
#         break
#     print(i)

# else:
#     print("hy")


# n=int(input("Enter the number"))
# for i in range(n):
#     print("hello world")


# n=int(input("Enter the number-"))
# for i in range(1,n+1):
#     print(i)


# n=int(input("Enter the number-"))
# for i in range(n,0,-1):
#     print(i)


# n=int(input("Enter the number-"))
# for i in range(1,11):
#     print(f"{n} x {i} = {n*i}")


# n=int(input("Enter the number-"))
# sum=0
# for i in range(1,n+1):
#     sum=sum+i
# print(sum)



# n=int(input("Enter the number-"))
# fac=1
# for i in range(1,n+1):
#     fac=fac*i
# print(fac)


# n=int(input("Enter the number-"))
# for i in range(1,n):
#     if n%i==0:
#         print(i)


# n=int(input("Enter the number-"))
# sum=0
# for i in range(1,n):
#     if n%i==0:
#         sum+=i           
# if sum==n:
#     print(f"{n} is a perfect number")
# else:
#     print(f"{n} is not a perfect number")



# for j in range(1,n+1):
#     sum=0
#     for i in range(1,j):
#         if j%i==0:
#             sum+=i
           
#     if sum==j:
#         print(f"{j} is a perfect number")
    # else:
    #     print(f"{j} is not a perfect number")




# n=int(input("Enter the number-"))
# isprime=True
# for i in range(2,n):
#     if n%i==0:
#         isprime=False
#         break

# if not isprime:
#     print(f"{n} is a prime number")
# else:
#     print(f"{n} is not a prime")   
     


# str=input("Enter the string-")

# rev=str[::-1]
# if rev==str:
#     print(f"{str} is a a palindrome")
# else:
#     print(f"{str} is not a palindrome")



# str=input("Enter the string-")
# leters="abcdefghijklmnopqrstuvwxyz"
# num="1234567890"

# count_let=0
# count_num=0
# count_special=0


# for i in str:
#     if i in leters:
#         count_let+=1
#     elif i in num:
#         count_num+=1
#     else:
#         count_special+=1

# print(f"Total letter={count_let}")            
# print(f"Total numbers={count_num}")            
# print(f"Total specical charecter={count_special}")            



# odd=0
# even=0
# n=int(input("Enter the number-"))
# for i in range(1,n+1):
#     if i%2==0:
#         even+=1
#     else:
#         odd+=1

# print(f"total even number {even}")            
# print(f"total odd number {odd}")            

#in -member ship operator

# str=input("Enter the string-")
# vowels="aeiouAEIOU"
# vowel_count=0

# for i in str:
#     if i in vowels:
#         vowel_count+=1

# print(f"total vowel are {vowel_count}")



# for i in range(1,21):
#     if i%3 == 0 and i%5 == 0:
#         print(i)



#prime number 
# n=int(input("Enter the number-"))
# count=0
# for i in range(1,n+1):
#     if n % i == 0:
#         count += 1

# if count == 2:
#     print(f"{n} is a prime number")
# else:
#     print(f"{n} is not prime")    



# n=int(input("Enter the number-"))
# sum=0
# for i in range(1,n+1):
#     if n%i==0:
#         sum+=i

# if sum==n:
#     print(f"{n} is perfect number")        
# print(sum)
        


# for i in range(2,51):
#     prime=True
#     for j in range(2,i):
#         if i%j==0:
#             prime=False

#     if prime:
#         print(i)       
# 
 


#print each digit of a number            
# num=1024
# for i in str(num):
#     print(i)



# WHILE LOOP-
#we have to make while condn false at some point otherwise it will become a infinite loop
# i = 0
# while i<11:#run untill condn is true
#     print(i)
#     i += 1
#     if i == 5:
#         break





# n=1024
# while n>0:
#     print(n % 10)# print last value
    
#     n = n // 10  # remove the last digit  



# n=1024
# sum=0
# while n>0:
#     rem = n % 10 # print last value
#     sum = sum + rem   
#     n = n // 10  # remove the last digit  

# print(sum)    




# n=int(input("ENter the number-"))
# rev = 0
# temp = n
# while n > 0:
#     rem = n % 10
#     rev = rev * 10 + rem
#     n = n // 10

# if temp == rev:
#     print("number is palindrome") 
# else:
#     print("not a palindrome")   
    




#armstrong number-jitne digit ka number hai utne ke power laga di har digit pa and then sum
#    agr number ka equal a gya toh armstrong
# ex-153
# 1^3 + 5^3 + 3^3  == 153  so,armstrong
# n=int(input("enter the number-"))
# copy=n
# k=len(str(n))
# new=0
# while n>0:
#     rem = n % 10
#     n = n//10
#     new = new + (rem**k)

# if copy == new:
#     print("armstrong")  
# else:
#     print("not a armstrong")      



# for n in range(11,5000):
#     copy=n
#     k=len(str(n))
#     new=0
#     while n>0:
#         rem = n % 10
#         n = n//10
#         new = new + (rem**k)

#     if copy == new:
#         print(f"{copy} is armstrong")  



#perfect number
# n=int(input("enter the number-"))
# sum=0
# for i in range(1,n):

#     if n % i == 0:
#         sum= sum +i
# if n == sum:
#     print("perfect number")
# else:
#     print("not a perfect number")  




n=int(input("enter the number-"))
for i in range(1,n+1):
        print(i*"*")


max=0
min=1000
for i in range(10):
    n = int(input("Enter the number-"))
    if n > max:
        max = n
    if n < min:
        min = n

print(f"the maximum number is-{max}")           
print(f"the minimum number is-{min}")            


  







        
    





        
        










                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          
