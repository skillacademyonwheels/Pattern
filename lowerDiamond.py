rowSize = int(input("enter the number of rows: "))

#loop for upper part 
for i in range(rowSize+1,0,-1): #loop for rows
  for j in range(rowSize-i+1,0,-1): #loop for columns
    print(end=" ")
  num = 1
  for j in range(2*i-1):
    print(end=str("*"))
  print()