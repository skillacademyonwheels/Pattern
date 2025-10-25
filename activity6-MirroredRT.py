n = int(input("Enter the Number of Rows: "))

for i in range(n):

    for j in range(n-i):
        print("*",end=" ")
    print()