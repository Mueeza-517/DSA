# -*- coding: utf-8 -*-
"""
Created on Thu Oct  2 01:37:11 2025

@author: User
"""

import matplotlib.pyplot as plt  
import pandas as pd 
df = pd.read_csv('population_by_country_2020.csv' )  
print(df.dtypes) 
list1 = df['Country (or dependency)'].values.tolist()  
list2 = df['Population (2020)'].values.tolist()  
plt.bar(list1, list2,width = 1, color = ['red', 'green']) 
plt.show()