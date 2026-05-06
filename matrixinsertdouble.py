# Create an empty matrix and define variable
matrix = []
values = 0

# Take one row as input (values separated by spaces)

#row = list(map(int, input("Enter row values: ").split()))
#matrix.append(row)

#Insert input values into a function

for i in range(0, 5):
    values = int(input("Insert values "))
    values = values * 2
    matrix.append(values)
    print(values)

#Output values multiplied by two

print(matrix)
