from task2 import railway_data
from task3 import day_mapping,trains_per_day_sorted
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import seaborn as sns


# lets visualize the data by taking random 10 values

railway_sample=railway_data.sample(10)



# days vs trains
df=trains_per_day_sorted.reset_index()
df.columns=["Day","Trains"]
df["Day_num"] = df["Day"].map(day_mapping)
df = df.sort_values("Day_num")
# print(df)

plt.figure(figsize=(8,5))
plt.plot(df["Day"], df["Trains"], marker="o", linestyle="-", color="b")

plt.title("Number of Trains per Day")
plt.xlabel("Day of Week")
plt.ylabel("Number of Trains")
plt.grid(True)




# most common Source stations:
station_counts = railway_data['Source_Station_Name'].value_counts()

top_10_stations = station_counts.head(10)

# Plot horizontal bar chart
plt.figure(figsize=(10,6))
plt.barh(top_10_stations.index[::-1], top_10_stations.values[::-1], color='skyblue') 
plt.xlabel("Number of Trains")
plt.ylabel("Source Station")
plt.title("Top 10 Most Common Source Stations")
plt.tight_layout()



station_counts = railway_data['Destination_Station_Name'].value_counts()
top_10_stations = station_counts.head(10)

# Plot horizontal bar chart
plt.figure(figsize=(10,6))
plt.barh(top_10_stations.index[::-1], top_10_stations.values[::-1], color='pink') 
plt.xlabel("Number of Trains")
plt.ylabel("Destinantion Station")
plt.title("Top 10 Most Common Destination Stations")
plt.tight_layout()




plt.show()


