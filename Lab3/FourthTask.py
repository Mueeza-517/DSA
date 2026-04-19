# -*- coding: utf-8 -*-
"""
Created on Thu Oct  2 02:22:13 2025

@author: User
"""
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('hourlySteps_merged.csv')
df['ActivityHour'] = pd.to_datetime(df['ActivityHour'])

df_april12 = df[df['ActivityHour'].dt.date == pd.to_datetime('2016-04-12').date()]
steps_by_hour = df_april12.groupby(df_april12['ActivityHour'].dt.hour)['StepTotal'].sum()

plt.figure(figsize=(7, 7))
plt.pie(steps_by_hour, labels=steps_by_hour.index, autopct='%0.1f%%', startangle=90)
plt.title("Hourly Steps Distribution on 12th April 2016")
plt.show()
