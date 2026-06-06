# name = input("Enter the string-")

# print(f"{(name[::-1])} is the reverse of {name}")
# print(len(name))
# print(name.upper())
# print(name.lower())



name = input("Enter the string-")
lowr=""
uppr=""
for i in name:
    if i.islower():
        lowr = lowr + i
    else:
        uppr = uppr + i  


print(lowr+uppr)





