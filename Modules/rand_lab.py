import numpy as np

def random_integers():
    low = int(input('Enter the lower Value (inc) : '))
    high = int(input('Enter the Higher Value (exc) : '))
    size = int(input('Enter the Number of Elements needed : '))
    print('The Random integers are : ',np.random.randint(low, high, size=size))
    

def random_decimals():
    size = int(input('Enter the Number of Elements needed : '))
    print('The Random Decimals are : ',np.random.rand(size))

def random_array():
    dim = int(input('Enter The Dimension of array needed : '))
    if dim == 1: 
        size = int(input('Enter The size of Array : '))
        print('The Resulatnt Array is given by ',np.random.random(size))
        return np.random.random(size)
    elif dim == 2:
        rows = int(input('Enter the No of rows needed : '))
        cols = int(input('Enter the no of cols needed : '))
        print('The Resultant Random array is given by : ',np.random.random((rows,cols)))
        return np.random.random((rows,cols))

def normal_distribution():
    loc = float(input('Enter the Mean of distribution : '))
    scale = float(input('Enter The Std of Data set : '))
    size = int(input('Enter The Number or shape of values'))
    print('The Non-uniform Random numbers are : \n',np.random.normal(loc, scale, size))
def random_permutation(arr):
    print('The Current Array is : \n',arr)
    print('The Shuffled array is : \n',np.random.permutation(arr))
    return np.random.permutation(arr)

def set_seed():
    np.random.seed(42)
    print('The Seed Has been set ')



def rand_lab(arr):
    current_array = arr
    while True:
        print('\n\nWelcome To Random Lab')
        print('Operations like : Gen random Data sets & numbers.')
        print('\nStatistics Lab Menu : ')
        print('1. Generate Random Integers')
        print('2. Generate Random Decimal vals')
        print('3. Generate Random Array ')
        print('4. Generate Normally Distributed vals')
        print('5. Generate Random Permutation')
        print('6. Set Random Seed')
        print('0 Back to Main Menu')
        
        choice = input('Enter Your Choice : ')
        
        if choice == "1": random_integers()
        elif choice == "2": random_decimals()
        elif choice == "3": current_array = random_array()
        elif choice == "4": normal_distribution()
        elif choice == "5": current_array = random_permutation(current_array)
        elif choice == "6": set_seed()
        elif choice == "0":break
        else: print("Invalid Choice!")
    return current_array