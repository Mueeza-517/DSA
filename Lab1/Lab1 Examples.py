# -*- coding: utf-8 -*-
"""
Created on Thu Sep 18 01:41:34 2025

@author: User
"""

#Example 1

a = 5
print("The value of a is:" , a )

#.....................

#Example 2

a = input("Enter the value:")
b = int(a)
print("you input" +str(b))

#.....................

#Example 3

array = [1,2,4]
arr = [[1,5,7],[4,6,8]]
print(array)
print(arr)

#Example 4

array = [0] * 10 #this will place the 5 at the 10 places
print(array)

import numpy as np
array = np.zeros(10)
print(array) #this will place the 5 at the 10 places

#...................

array1 = [[0 for x in range(4)] for y in range(3)] 
print(array1) #this will first specify the 3D array and each array consist of the 
#four elements each

#Eample 5

import random

array2 = []
min = 0
max = 20
n = 5
for i in range (0 , n):
    num = random.randint(min , max)
    array2.append(num)
    print(array2)
    
#..................
    
#Example 6
 
str_char = ["U" , "E" , "T"]
#print(str_char[-1])
for x in range(len(str_char)):
    print(str_char[x])
    
    ar = [7,7,9,0,7]
#ar.reverse() 
#print(ar) 
for i in range(len(ar)-1,-1,-1):
    print(ar[i])
    
#..................

#Example 7

arry = [4,6,7,8,3,2]
print(arry[2:])
print(arry[1:3])
print(arry[:2])
print(arry[-2:])

#..................

#Example 8
given_file = open(file = 'test.txt', mode = 'r') 
lines = given_file.read () 
 
numbers = [] 
arr = lines.split() 
for s in arr: 
    num = int(s) 
    numbers.append(num) 
 
print(numbers) 

#..................

arr = ['Hello world', 'UET'] 
f = open (file="text.txt", mode="w") 
for i in arr: 
    f.write (i + "\n") 
