import numpy as np

def one_D_arr():
    n = int(input('Enter Number of Elements : '))
    elements = []
    for i in range(n):
        num = int(input(f"Enter element {i+1}: "))
        elements.append(num)
    arr = np.array(elements)
    print('Your Numpy Array: ',arr)
    return arr
def two_D_arr():
    n = int(input('Enter Number of Roms : '))
    m = int(input('Enter Number of Cols : '))
    elements = []
    for i in range(n):
        row = []
        for j in range(m):
            num = int(input(f'Enter Element at arr[{i}][{j}] : '))
            row.append(num)
        elements.append(row)

    arr = np.array(elements)
    print('Your 2D Numpy Array is: \n',arr)    
    return arr
def zeros_arr():
    n = int(input('Enter Number of Rows : '))
    m = int(input('Enter Number of Cols : '))        
    arr = np.zeros((n,m))
    print('Your Numpy Zeros Array is: \n',arr)
    return arr
def ones_arr():
    n = int(input('Enter Number of Rows : '))
    m = int(input('Enter Number of Cols : '))        
    arr = np.ones((n,m))
    print('Your Numpy Ones Array is: \n',arr)
    return arr
def numrange_arr():
    start = int(input('Enter The Starting Value (included): '))
    stop = int(input('Enter The Ending Value (excluded): '))
    step = int(input('Difference B/w consequtive Values: '))
    arr = np.arange(start,stop,step)
    print('The Seq Of nums in specified range are : ',arr)
    return arr


def arr_creation():
    print('\nArray Creation SubMenu : ')
    print('1. Create a 1D array')
    print('2. Create a 2D array')
    print('3. Create a Zero array')
    print('4. Create a Unity Array')
    print('5. Create an array using numerical range')
    choice = input("Enter your choice: ")
    
    if choice == "1":   return one_D_arr()
    elif choice == "2": return two_D_arr()
    elif choice == "3": return zeros_arr()
    elif choice == "4": return ones_arr()
    elif choice == "5": return numrange_arr()
    else:   print("Invalid choice!")
    

def arr_inspection(arr):
    print('The Current Array in Memory : \n',arr)
    print('The dimensions of the Array are : ',arr.ndim)
    print('The Shape of Array is : ',arr.shape)
    print('The Size Of the Array is : ',arr.size)
    print('Data Type : ',arr.dtype)
    print('Memory Occupied by the array (bytes) : ',arr.nbytes)


def arr_indexing(arr):
    print('Dimensions of Curr array : ',arr.ndim)
    print('Shape of Curr array : ',arr.shape)
    
    if arr.ndim == 1:
        i = int(input('Enter the Index of Element to be Accessed : '))
        print(f'The Element at arr[{i}] is : ',arr[i])
    elif arr.ndim == 2:
        r = int(input('Enter the Row index of the Element '))
        c = int(input('Enter the Col index of the Element '))
        print(f'The Element atindex arr[{r}][{c}] is : ',arr[r][c])
    else: print('Unsupported Dimensions')


def arr_slicing(arr):
    print('Dimensions of Curr array : ',arr.ndim)
    print('Shape of Curr array : ',arr.shape)
    
    if arr.ndim == 1:
        start = int(input('Enter the start Index for Slicing (inc) : '))
        stop  = int(input('Enter the Stop  Index for slicing (exc) : '))
        step  = int(input('Enter the Step Value for Slicing : '))
        res = arr[start:stop:step]
    elif arr.ndim == 2:
        rstart = int(input('Enter the start Index of Row for Slicing (inc) : '))
        rstop  = int(input('Enter the Stop  Index of Row for slicing (exc) : '))
        rstep  = int(input('Enter the Step Value of Row for Slicing : '))
        cstart = int(input('Enter the start Index of Col for Slicing (inc) : '))
        cstop  = int(input('Enter the Stop  Index of Col for slicing (exc) : '))
        cstep  = int(input('Enter the Step Value of col for Slicing : '))
        res = arr[rstart:rstop:rstep,cstart:cstop:cstep]
        
    print('The Resulting Array after Slicing is : \n',res)
    return res

def array_lab(arr):
    current_array = arr

    while True:
        print("\n\nWelcome to Array Lab!")
        print("Create, Inspect and Manipulate Arrays.")    
        print('\nArray Lab Menu : ')
        print('1. Create a new Array ')
        print('2. Inspect an existing array')
        print('3. Array Indexing')
        print('4. Array slicing')
        print('0. Back TO main Menu')

        choice = input("Enter your choice: ")

        if choice == "1":   current_array = arr_creation()
        elif choice == "2": arr_inspection(current_array)
        elif choice == "3": arr_indexing(current_array)
        elif choice == "4": arr_slicing(current_array)
        elif choice == "0": break
        else:   print("Invalid choice!")
        
    return current_array

            

def devTest():
    arr_creation()