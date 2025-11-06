array = [[None]*3]*4
print(array)

array[0][0] = 'Test'
print(f'\n{array}')

array_2 = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print(array_2)
print(array_2[1])
print(array_2[1][1])

array_2[1][1] = 'Test'
print(array_2)