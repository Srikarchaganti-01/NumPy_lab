import numpy as np

def cen_ten(arr):
    print('The Current Array is : \n',arr)
    if arr.ndim == 1:
        print('The Mean of of the data is : ',np.mean(arr))
        print('The Median of of the data is : ',np.median(arr))
    elif arr.ndim == 2:
        print('The Mean of  the data col wise is : ',np.mean(arr,axis = 0))
        print('The Median of  the data col wise is : ',np.median(arr,axis = 0))
        print('The Mean of  the data row wise is : ',np.mean(arr,axis = 1))
        print('The Median of  the data row wise is : ',np.median(arr,axis=1))
        print('The Mean of entire data  is : ',np.mean(arr))
        print('The Median of entire the data is : ',np.median(arr))           
def dat_dis(arr):
    print('The Current Array is : \n',arr)
    if arr.ndim == 1:
        print('The variance of the data is : ',np.var(arr))
        print('The Standard Deviation of the data is : ',np.std(arr))
        print('The Range of the data is : ',np.ptp(arr))
    elif arr.ndim == 2:
        print('The var of  the data col wise is : ',np.var(arr,axis = 0))
        print('The standard deviation of  the data col wise is : ',np.std(arr,axis = 0))
        print('The Range of the data col wise is : ',np.ptp(arr,axis = 0))
        print('The var of  the data row wise is : ',np.var(arr,axis = 1))
        print('The standard deviation of  the data row wise is : ',np.std(arr,axis=1))
        print('The Range of the data row wise is : ',np.ptp(arr,axis = 1))
        print('The var of entire data  is : ',np.var(arr))
        print('The standard deviation of entire the data is : ',np.std(arr))
        print('The Range of the Entire data is : ',np.ptp(arr))               
def min_max(arr):
    print('The Current Array is : \n',arr)
    print('The Minimum val of the data is : ',np.min(arr))
    print('The Maximum Val of the data is : ',np.max(arr))
    print('The Sum of the data is : ',np.sum(arr))
    print('The cumulative Sum of the data is : ',np.cumsum(arr))
    print('The Product of the data is : ',np.prod(arr))
def per_qua(arr):
    print('The Current Array is : \n',arr)
    Q1 = np.percentile(arr,25)
    Q2 = np.percentile(arr,50)
    Q3 = np.percentile(arr,75)
    print('Q1 (25th Percentile) : ',Q1)
    print('Q2 (50th Percentile) : ',Q2)
    print('Q3 (75th Percentile) : ',Q3)
    print('Interquartile Range : ',Q3-Q1)
def co_rel(arr):
    print("The Current Array is given by : \n",arr)
    first_arr = arr
    n = int(input('Enter Number of Elements of Second Array : '))
    elements = []
    for i in range(n):
        num = int(input(f"Enter element {i+1}: "))
        elements.append(num)

    second_arr = np.array(elements)
    print('Your Array To relate is : \n',second_arr)
    corel = np.corrcoef(first_arr,second_arr)
    covar = np.cov(first_arr,second_arr)
    print('The Co-Relation of Two arrays is : ',corel)
    print('The Co-Variance of two arrays is : ',covar) 
def stats_lab(arr):
    current_array = arr
    while True:
        print('\n\nWelcome To Statistics Lab')
        print('Operations like : Mean, Median, Var, Standard Deviation of Data set')
        print('\nStatistics Lab Menu : ')
        print('1. Central Tendency')
        print('2. Data Dispersion')
        print('3. Min, Max, and Summation ')
        print('4. Percentiles and Quartiles')
        print('5. Correlation and Covariance')
        print('0 Back to Main Menu')
        
        choice = input('Enter Your Choice : ')
        
        if choice == "1": cen_ten(current_array)
        elif choice == "2": dat_dis(current_array)
        elif choice == "3": min_max(current_array)
        elif choice == "4": per_qua(current_array)
        elif choice == "5": co_rel(current_array)
        elif choice == "0":break
        else: print("Invalid Choice!")