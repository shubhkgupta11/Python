# n=int(input("enter the number-"))
# high=0
# low=0

# while n>0:
#     rem = n % 10
#     if rem>high :
#         temp = high
#         high = rem
#         low = temp


#     elif rem<high and rem>low:
#         low = rem

#     n = n // 10  
  

# print(f"the highest number is {high}")   
# print(f"the second highest number is {low}")
    



# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input(""))
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end="")
    for k in range(2*i-1):
        print("H",end="")
    print()        
    
for i in range(n+1):
    print((n//2)*" ",end="")
    print(n*"H",end="")
    for j in range(3*n):
        print(" ",end="")
    print(n*"H",end="")
    print()

for i in range(n//2+1):
    print((n//2)*" ",end="")    
    print(n*5*"H")
      

# print((n//2)*" ",end="")    
# print(n*5*"H")
# print((n//2)*" ",end="")   
# print(n*5*"H")
# print((n//2)*" ",end="") 
# print(n*5*"H") 
     
for i in range(n+1):
    print((n//2)*" ",end="")
    print(n*"H",end="")
    for j in range(3*n):
        print(" ",end="")
    print(n*"H",end="")
    print()   
    
    
for i in range(n,0,-1):
    for j in range(n-i+(4*n)):
        print(" ",end="")
    for k in range(2*i-1):
        print("H",end="")
    print()    
            
    
    
             