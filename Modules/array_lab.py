import numpy as np

def one_D_arr():
    n = int(input('Enter Number of Elements : '))
    elements = []
    for i in range(n):
        num = int(input(f"Enter element {i+1}: "))
        elements.append(num)
    arr = np.array(elements)
    print('Your Numpy Array: ',arr)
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
def zeros_arr():
    n = int(input('Enter Number of Rows : '))
    m = int(input('Enter Number of Cols : '))        
    arr = np.zeros((n,m))
    print('Your Numpy Zeros Array is: \n',arr)
def ones_arr():
    n = int(input('Enter Number of Rows : '))
    m = int(input('Enter Number of Cols : '))        
    arr = np.ones((n,m))
    print('Your Numpy Ones Array is: \n',arr)
def numrange_arr():
    start = int(input('Enter The Starting Value (included): '))
    stop = int(input('Enter The Ending Value (excluded): '))
    step = int(input('Difference B/w consequtive Values: '))
    arr = np.arange(start,stop,step)
    print('The Seq Of nums in specified range are : ',arr)
def arr_creation():
    print('\nArray Creation SubMenu : ')
    print('1. Create a 1D array')
    print('2. Create a 2D array')
    print('3. Create a Zero array')
    print('4. Create a Unity Array')
    print('5. Create an array using numerical range')
    print('0. Back to Array Lab Menu')
    choice = input("Enter your choice: ")
    
    if choice == "1":   one_D_arr()
    elif choice == "2": two_D_arr()
    elif choice == "3": zeros_arr()
    elif choice == "4": ones_arr()
    elif choice == "5": numrange_arr()
    elif choice == "0": back_2_alm()
    else:   print("Invalid choice!")
    

def arr_inspection():
    pass


def arr_indexing():
    pass


def arr_slicing():
    pass


def arr_properties():
    pass






def back_2_alm():
    pass
def back_2_mm():
    pass


def array_lab():
    print("\n\nWelcome to Array Lab!")
    print("Create, Inspect and Manipulate Arrays.")
    
    print('\nArray Lab Menu : ')
    print('1. Create a new Array ')
    print('2. Inspect an existing array')
    print('3. Array Indexing')
    print('4. Array Properties')
    print('0. Back TO main Menu')
    
    choice = input("Enter your choice: ")
        
    if choice == "1":   arr_creation()
    elif choice == "2": arr_inspection()
    elif choice == "3": arr_indexing()
    elif choice == "4": arr_slicing()
    elif choice == "0": back_2_mm()
    else:   print("Invalid choice!")
        
def devTest():
    numrange_arr()