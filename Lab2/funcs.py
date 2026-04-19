# -*- coding: utf-8 -*-
"""
Created on Thu Sep 25 01:24:39 2025

@author: User
"""

#problem1

import random

def RandomArray(size):
  result = []
  for i in range(size):
      result.append(random.randint(0,100))
  return result

size = int(input("Enter the size of the Array: "))
print(RandomArray(size))


def ShuffleArray(Array , start = 0 , end = None):
    if end is None:
        end = len(Array) - 1
    subarray = Array[start : end + 1]  
    random.shuffle(subarray)   
    Array[start: end + 1] = subarray
    return Array

