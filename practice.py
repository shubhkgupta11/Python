# 1
# 12
# 123
# 1234   
n=int(input("Enter the number"))
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end="")
    print()  

# ****
# ***
# **
# *      
n=int(input("Enter the number"))
for i in range(n):
    for j in range(n-i):
        print("*",end="")
    print()    


# 1
# 22
# 333
# 4444
n=int(input("Enter the number"))
for i in range(1,n+1):
    for j in range(1,i+1):
        print(i,end="")
    print()




#    *
#   ***
#  *****
# *******
n=int(input("Enter the number"))
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end="")
    for k in range(2*i-1):
        print("*",end="")
    print()    



#    *
#   **
#  ***
# ****
n = int(input("Enter the number-"))
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end="")
    for k in range(i):
        print("*",end="")
    print()       



# *****
#  ****
#   ***
#    **
#     *       
n = int(input("Enter the number-"))
for i in range(n,0,-1):
    for j in range(n-i):
        print(" ",end="")
    for k in range(i):
        print("*",end='')
    print()
 


# *******
#  *****
#   ***
#    *
n=int(input("Enter the number"))
for i in range(n,0,-1):
    for j in range(n-i):
        print(" ",end="")
    for k in range(2*i-1):
        print("*",end="")
    print()




#    * 
#   ***    
#  *****
# *******
#  *****
#   ***
#    *
n = int(input("Enter the number-"))
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end='')
    for k in range(2*i-1):
        print("*",end='')
    print()
for i in range(n-1,0,-1):
    for j in range(n-i):
        print(" ",end="")
    for k in range(2*i-1):
        print("*",end='')
    print()    

 


# 5
# 54
# 543
# 5432
# 54321  
n = int(input("enter the number-"))
for i in range(1,n+1):
    for j in range(i,i+1 ):
        for k in range(j):
            print(n-k,end="")
    print()

  


#Floyd's Triangle
# 1 
# 2 3 
# 4 5 6 
# 7 8 9 10     
n=int(input("Enter the number-"))
cont=1
for i in range(1,n+1):
    for j in range(1,i+1):
        print(cont,end=' ')
        cont+=1
    print()   







