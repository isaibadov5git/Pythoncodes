matrix = [ [1, 2, 4, 29],
           [3, 4, 6, 1] ]
print(len(matrix))
print(len(matrix[0]))
# Printing every element in the matrix
# Outer loop to work with the number of rows
for i in range(len(matrix)):
  # Inner loop to work with the number of element in the row
  for j in range(len(matrix[i])):
    print(matrix[i][j], end = ' ')
  print('')

