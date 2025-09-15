import numpy as np 
import pandas as pd 
from collections import Counter
from statistics import mean, median, mode


data = [12, 45, 23, 67, 23, 45, 78, 56, 34, 23, 89, 90, 45, 67, 80, 56, 34, 12, 23, 45,
        67, 45, 34, 23, 12, 56, 78, 90, 100, 34, 23, 45, 67, 89, 90, 23, 45, 67, 23, 45]

min_val = min(data)
max_val = max(data)


bins = np.linspace(min_val, max_val, 21)  

freq, edges = np.histogram(data, bins)
percent = (freq / len(data)) * 100


group_labels = [f"{round(edges[i], 2)} - {round(edges[i+1], 2)}" for i in range(len(edges)-1)]
midpoints = [(edges[i] + edges[i+1]) / 2 for i in range(len(edges)-1)]

df = pd.DataFrame({
    "Interval": group_labels,
    "Midpoint": midpoints,
    "Frequency": freq,
    "Percentage": percent
})


raw_mean = mean(data)
raw_median = median(data)
try:
    raw_mode = mode(data)
except:
    raw_mode = "No unique mode"


grouped_mean = np.average(midpoints, weights=freq)
grouped_median = df.loc[df["Frequency"].cumsum() >= len(data)/2].iloc[0]["Midpoint"]
grouped_mode = df.loc[df["Frequency"].idxmax()]["Midpoint"]


print("\nGrouped Frequency Table:")
print(df.to_string(index=False))

print("\nStatistics for Raw Data:")
print(f"Mean: {raw_mean:.2f}")
print(f"Median: {raw_median}")
print(f"Mode: {raw_mode}")

print("\nStatistics for Grouped Data (Approximated):")
print(f"Grouped Mean: {grouped_mean:.2f}")
print(f"Grouped Median (class midpoint): {grouped_median}")
print(f"Grouped Mode (class midpoint): {grouped_mode}")