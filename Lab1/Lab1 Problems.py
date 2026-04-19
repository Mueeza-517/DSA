# -*- coding: utf-8 -*-
"""
Created on Sun Sep 21 02:11:45 2025

@author: User
"""

#Problem 1

def SearchA(Arr , x):
    indices = []
    for i in range(len(Arr)):
        if Arr[i] == x:
            indices.append(i)
    return indices
        
        
X = [22,2,1,7,11,13,5,2,9]     
print(SearchA(X , 2))  


#Problem 2

def SearchB(Arr, x):
    low = 0
    high = len(Arr) - 1

    while low <= high:
        mid = (low + high) // 2   
        if Arr[mid] == x:
            indices = [mid]

            left = mid - 1
            while left >= 0 and Arr[left] == x:
                indices.append(left)
                left -= 1

            right = mid + 1
            while right < len(Arr) and Arr[right] == x:
                indices.append(right)
                right += 1

            return sorted(indices)

        elif Arr[mid] > x:
            high = mid - 1        
        else:
            low = mid + 1

    return []


# Example 3
Y = [1,2,2,5,7,9,11,13,22]
print(SearchB(Y, 2))    

#Problem 3
def Minimum(Arr, starting, ending):
    min_index = starting
    for i in range(starting, ending + 1):
        if Arr[i] < Arr[min_index]:
            min_index = i
    return min_index

Arr = list(map(int, input("Enter array elements separated by space: ").split()))

starting = int(input("Enter starting index: "))
ending = int(input("Enter ending index: "))

result = Minimum(Arr, starting, ending)

print("Index of minimum element:", result)
print("Minimum element value:", Arr[result])

#Problem 4

def Sort(Arr):
 for j in range(len(Arr) - 1):
    for i in range(len(Arr) - 1):
     if Arr[i] > Arr[i + 1]:
        Arr [i] , Arr [i + 1] =  Arr [i + 1] ,  Arr [i]
 return Arr

Arr = list(map(int, input("Enter array elements separated by space: ").split()))
result = Sort(Arr)
print(Arr)

#Problem 5

def ReverseString(s , starting , ending):
    portion = s[starting:ending + 1]
    return portion[::-1]

s = input("Enter the string: ")
starting = int(input("Enter starting index: "))
ending = int(input("Enter ending index: "))
result = ReverseString(s , starting , ending)
print("Reverse String ",result)

#Problem 6

def SumIterative(number):
    total = 0
    while number > 0:
         total += number % 10
         number //= 10
    return total

def SumRecursive(number):
    if number == 0:
     return 0
    return number % 10 + SumRecursive(number // 10)

number = int(input("Enter a number : "))
print("Sum Iterative" , SumIterative(number))
print("Sum Recursive" , SumRecursive(number))

#Problem 7

import numpy as np

A = np.array([
    [1 , 13 , 13],
    [5 , 11 , 6],  
    [4 , 4 , 9]
    ])

row_sum = np.sum(A , axis = 1)
column_sum = np.sum(A , axis = 0)

print("Row Sum is", row_sum)
print("Column Sum is", column_sum)

#Problem 8

def Sort(Arr):
 for j in range(len(Arr) - 1):
    for i in range(len(Arr) - 1):
     if Arr[i] > Arr[i + 1]:
        Arr [i] , Arr [i + 1] =  Arr [i + 1] ,  Arr [i]
 return Arr

Array1= list(map(int,input("Enter the Array 1 seperated by spaces: ").split()))
Array2 = list(map(int,input("Enter the Array 2 seperated by spaces: ").split()))

Arr = Array1 + Array2
print(Sort(Arr))

#Problem 9

def isPliandrome(s):
   if len(s) <= 1:
      return True
   if s[0] != s[-1]:
       return False
   return isPliandrome(s[1:-1])
s = input("Enter a String to check weather it is pliandrome or not : ")

if isPliandrome(s):
    print("pliandrome")
else:
    print(" Not pliandrome")
    
#Problem 10

def sort(Arr):
    Arr.sort()
    neg = [x for x in Arr if x < 0]
    pos = [x for x in Arr if x >= 0]
    return [x for pair in zip(neg , pos) for x in pair ] + pos[len(neg):] + neg[len(pos):]
print(sort([10, -1, 9, 20, -3, -8, 22, 9, 7]))
    

    