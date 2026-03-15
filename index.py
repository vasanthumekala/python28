n = int(input())

k = n
number = ""
for i in range(1,n+1):
    space = " " * (k-1)
    number = number +(str(i)+" ")
    k = k-1
    print(space+number)

for i in range(n):
    stars = ""
    for j in range(1,n-i):
        stars = stars +  (str(j) + " ")
        spaces = " " * (i+1)
    print(spaces + stars) 
    
# number diamond pattern