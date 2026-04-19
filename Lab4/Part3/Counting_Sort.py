# -*- coding: utf-8 -*-
"""
Created on Thu Oct  9 13:53:24 2025

@author: User
"""

def counting_sort(arr):
    if not arr:
        return arr

    max_val = max(arr)
    min_val = min(arr)
    range_of_elements = max_val - min_val + 1
    count = [0] * range_of_elements

    for num in arr:
        count[num - min_val] += 1

    for i in range(1, len(count)):
        count[i] += count[i - 1]

    output = [0] * len(arr)
    for num in reversed(arr):
        count[num - min_val] -= 1
        output[count[num - min_val]] = num

    for i in range(len(arr)):
        arr[i] = output[i]

    return arr
arr = [14, 2, 7, 1, 13]
counting_sort(arr)
print(arr)
