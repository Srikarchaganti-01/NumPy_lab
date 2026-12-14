import numpy as np

def mat_creation(rows,cols):
    n = rows
    m = cols
    elements = []
    for i in range(n):
        row = []
        for j in range(m):
            num = int(input(f'Enter Element at arr[{i}][{j}] : '))
            row.append(num)
        elements.append(row)

    arr = np.array(elements)
    print('Your New Numpy Array is: \n',arr)    
    return arr
def mat_add(arr):
    print('The Current array is : \n',arr)
    rows, cols = arr.shape
    newarr = mat_creation(rows,cols)
    res = np.add(arr,newarr)
    print('The Resultant array is : \n',res)
def mat_sub(arr):
    print('The Current array is : \n',arr)
    rows, cols = arr.shape
    newarr = mat_creation(rows,cols)
    res = np.subtract(arr,newarr)
    print('The Resultant array is : \n',res)
def mat_mul(arr):
    print('The Current array is : \n',arr)
    rows, cols = arr.shape
    newarr = mat_creation(rows,cols)
    res = np.matmul(arr,newarr)
    print('The Resultant array is : \n',res)
def elem_mul(arr):
    print('The Current array is : \n',arr)
    rows, cols = arr.shape
    newarr = mat_creation(rows,cols)
    res = np.multiply(arr,newarr)
    print('The Resultant array is : \n',res)
def mat_trans(arr):
    print('The Current array is : \n',arr)
    print('The Transposed array is : \n',arr.T)
def mat_inv(arr):
    print('The Current array is : \n',arr)
    print('The Inversed array is : \n',np.linalg.inv(arr))
def mat_det(arr):
    print('The Current array is : \n',arr)
    print('The Determinant of array is : \n',np.linalg.det(arr))
def mat_tra(arr):
    print('The Current array is : \n',arr)
    print('The Trace of array is : \n',np.trace(arr))

def matrix_cal(arr):
    current_array = arr
    while True:
        print('Welcome To Matrix Caluculator')
        print('Operations like : ADD MUL Transpose & Det Of Matrices.')
        print('\nMatrix Caluculator Engine Menu : ')
        print('1. Matrix Addition')
        print('2. Matrix Sutraction')
        print('3. Element-wise multiplication')
        print('4. Matrix Multiplication')
        print('5. Transpose')
        print('6. Inverse ')
        print('7. Determinant of Matrix')
        print('8. Trace of Matrix')
        print('0 Back to Main Menu')
        
        choice = input('Enter Your Choice : ')
        
        if choice == "1": mat_add(current_array) 
        elif choice == "2": mat_sub(current_array)
        elif choice == "3": elem_mul(current_array)
        elif choice == "4": mat_mul(current_array)
        elif choice == "5": mat_trans(current_array)
        elif choice == "6": mat_inv(current_array)
        elif choice == "7": mat_det(current_array)
        elif choice == "8":mat_tra(current_array)
        elif choice == "0":break
        else: print("Invalid Choice!")
