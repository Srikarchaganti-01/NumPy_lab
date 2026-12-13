import numpy as np

def reshape_arr(arr):
    print("The current shape of The Array is : ",arr.shape)
    print("The Total Elements in array is : ",arr.size)
    rows = int(input('Enter The Desired Resultant array rows : '))
    cols = int(input('Enter The Desired Resultant array cols : '))
    res = arr.reshape(rows,cols)
    print('The Resultant array after reshaping is : \n',res)
    return res
def flatten_arr(arr):
    print("The current shape of The Array is : ",arr.shape)
    print("The Array is given by : \n",arr)
    res = arr.flatten()
    print('The Resultant Flattened Array is \n',res)
    return res
def transp_arr(arr):
    print("The current shape of The Array is : ",arr.shape)
    print("The Array is given by : \n",arr)
    res = arr.T
    print('The Resultant Transpose of is \n',res)
    return res
def conc_arr(arr):
    print("The First Array is given by : \n",arr)
    first_arr = arr
    n = int(input('Enter Number of Elements of Second Array : '))
    elements = []
    for i in range(n):
        num = int(input(f"Enter element {i+1}: "))
        elements.append(num)
    second = np.array(elements)
    print('Your Second Array: ',second)
    res = np.concatenate((first_arr,second)) 
    print('The Resultannt Array is Given By : ',res)
    return res
def vstack_arr(arr):
    print("The First Array is given by : \n",arr)
    first_arr = arr
    n = int(input('Enter Number of Rows : '))
    m = int(input('Enter Number of Cols : '))
    elements = []
    for i in range(n):
        row = []
        for j in range(m):
            num = int(input(f'Enter Element at arr[{i}][{j}] : '))
            row.append(num)
        elements.append(row)

    second_arr = np.array(elements)
    print('Your Second Array is: \n',second_arr)
    res = np.vstack((first_arr,second_arr))
    print('The Resultant Array given by : \n',res)    
    return res
def hstack_arr(arr):
    print("The First Array is given by : \n",arr)
    first_arr = arr
    n = int(input('Enter Number of Rows : '))
    m = int(input('Enter Number of Cols : '))
    elements = []
    for i in range(n):
        row = []
        for j in range(m):
            num = int(input(f'Enter Element at arr[{i}][{j}] : '))
            row.append(num)
        elements.append(row)

    second_arr = np.array(elements)
    print('Your Second Array is: \n',second_arr)
    res = np.hstack((first_arr,second_arr))
    print('The Resultant Array given by : \n',res) 
def split_arr(arr):
    print("The Total Elements in array is : ",arr.size)
    n = int(input('Enter a number sucj that (N%n == 0) : '))
    if arr.ndim == 1:
        res = np.split(arr,n)
        print('The Split arrays are : \n',res)
    elif arr.ndim == 2:
        axis = int(input('Enter the Direction of Split '))
        res = np.split(arr,n,axis)
        print('The Split arrays are : \n',res)
    else: 
        print('Higher DImension Plase Get The fuck Out of here ')
def sort_arr(arr):
    print("The Array is given by : \n",arr)
    if arr.ndim == 1:
        res = np.sort(arr)
        print('The Sorted Array is given by : ',res)
        return res
    elif arr.ndim == 2:
        axis = int(input('Enter The Direction of sorting in 2d arrays '))
        res = np.sort(arr,axis=axis)
        print('The resultand Sorted array in Given Direction given by : \n',res)
        return res


def array_trans(arr):
    current_array = arr
    
    while True:
        print('\nWelcome To Array Tansformer ')
        print('Operations like : Reshape Sort split stack etc. ')
        print('\n Array Transformer Menu : ')
        print('1. Reshape The Array')
        print('2. Flatten The Array')
        print('3. Transpose The Array ')
        print('4. Concatenate The Array')
        print('5. Vertical Stack ')
        print('6. Horizontal Stack ')
        print('7. Splitting of array ')
        print('8. Sorting of array ')
        print('0 Back to Main Menu')
        
        choice = input('Enter Your Choice : ')
        
        if choice == "1": current_array = reshape_arr(current_array)
        elif choice == "2":current_array = flatten_arr(current_array)
        elif choice == "3":current_array = transp_arr(current_array)
        elif choice == "4":current_array = conc_arr(current_array)
        elif choice == "5":current_array = vstack_arr(current_array)
        elif choice == "6":current_array = hstack_arr(current_array)
        elif choice == "7":split_arr(current_array)
        elif choice == "8":current_array = sort_arr(current_array)
        elif choice == "0":break
        else: print("Invalid Choice!")
        
    return current_array