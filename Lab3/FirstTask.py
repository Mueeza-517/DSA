# -*- coding: utf-8 -*-
"""
Created on Thu Oct  2 01:56:05 2025

@author: User
"""

import matplotlib.pyplot as plt  
import pandas as pd 
df = pd.read_csv('dailySteps_merged.csv' )  
print(df.dtypes) 
list1 = df['Id'].values.tolist()  
list2 = df['StepTotal'].values.tolist()  
plt.plot(list1, list2, color = 'green') 
plt.show()