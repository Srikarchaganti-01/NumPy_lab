import numpy as np

def g_fil(arr):
    print('The Current Array to be filtered is : \n',arr)
    num = int(input('Enter the val of num to be compared with : '))
    res = arr[arr > num]
    print('The Resultant Array is Given as : ',res)
    return res

def l_fil(arr):
    print('The Current Array to be filtered is : \n',arr)
    num = int(input('Enter the val of num to be compared with : '))
    res = arr[arr < num]
    print('The Resultant Array is Given as : ',res)
    return res

def r_fil(arr):
    print('The Current Array to be filtered is : \n',arr)
    num1 = int(input('Enter the val of num to be compared with (low): '))
    num2 = int(input('Enter the val of num to be compared with (high): '))
    res = arr[(arr >= num1) & (arr <= num2)]
    print('The Resultant Array is Given as : ',res)
    return res

def e_fil(arr):
    print('The Current Array to be filtered is : \n',arr)
    res = arr[arr % 2 == 0]
    print('The Resultant Array is Given as : ',res)
    return res

def o_fil(arr):
    print('The Current Array to be filtered is : \n',arr)
    res = arr[arr % 2 != 0]
    print('The Resultant Array is Given as : ',res)
    return res

def u_fil(arr):
    print('The Current Array to be filtered is : \n',arr)
    res = np.unique(arr)
    print('The Resultant Array is Given as : ',res)
    return res




def filtering_eng(arr):
    current_array = arr
    while True:
        print('Welcome To Filtering Engine')
        print('Operations like : Boolean Indexing,Conditional Filtering etc')
        print('\nFilterning Engine Menu : ')
        print('1. Greater Filter')
        print('2. Lower Filter')
        print('3. Filter val in Range')
        print('4. Filter Even nos')
        print('5. Filter Odd nos')
        print('6. Filter Unique vals')
        print('0 Back to Main Menu')
        
        choice = input('Enter Your Choice : ')
        
        if choice == "1": current_array = g_fil(current_array)
        elif choice == "2": current_array = l_fil(current_array)
        elif choice == "3": current_array = r_fil(current_array)
        elif choice == "4": current_array = e_fil(current_array)
        elif choice == "5": current_array = o_fil(current_array)
        elif choice == "6": current_array = u_fil(current_array)
        elif choice == "0":break
        else: print("Invalid Choice!")
    return current_array