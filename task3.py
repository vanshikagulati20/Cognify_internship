import pandas as pd
import matplotlib.pyplot as plt
from task2 import railway_data,trains_per_days
import seaborn as sns

# --------------- Level 3: Advanced Data Analysis ------------------



# Task 3.1


days=['Monday','Tuesday','Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
trains_per_day=railway_data['Day_Name'].value_counts()
trains_per_day_sorted=trains_per_day.reindex(days)



# --Distribution of trains throughout week

plt.figure(figsize=(10,6))
bars=plt.bar(trains_per_day_sorted.index,trains_per_day_sorted.values,color='purple')
plt.title("Distribution of Train Journeys Throughout the Week", fontsize=18)
plt.xlabel('Day of week', fontsize=16)
plt.ylabel('No of trains',fontsize=16)
plt.xticks(rotation=45, ha='right') 

for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2.0, yval, int(yval), va='bottom', ha='center')

# --some trends in train operations:
# 1. No of source vs destination stations

Source_stations = railway_data['Source_Station_Name'].nunique()
Destinantion_Stations= railway_data['Destination_Station_Name'].nunique()

plt.figure(figsize=(10,8))
plt.title("Source vs Destination Stations")
plt.pie([Source_stations,Destinantion_Stations],labels=['Source stations','Destination stations'],startangle=45,autopct='%1.1f%%',shadow=True)
# plt.show()

# 2. Daily  vs Non daily trains
# print(railway_data.head())

daily_trains=railway_data[railway_data['Is_Daily']].shape[0]
non_daily_trains=railway_data[~railway_data['Is_Daily']].shape[0]

plt.figure(figsize=(10,6))
plt.title("Daily  vs Non daily trains")
colors=["#66fff5","#b399ff"]
plt.pie([daily_trains,non_daily_trains],labels=["Daily","Non-Daily"],autopct="%1.1f%%",colors=colors)
# plt.show()




# Task 3.2

day_mapping={
    "Monday": 1, "Tuesday": 2, "Wednesday": 3, 
    "Thursday": 4, "Friday": 5, "Saturday": 6, "Sunday": 7
}



df=pd.DataFrame({'Day_Num':[day_mapping[d] for d in days], 'No_of_trains': trains_per_day_sorted.values})
cor_matrix=df.corr()
plt.figure(figsize=(6,4))
sns.heatmap(cor_matrix, annot=True, cmap="Blues", cbar=True, fmt=".2f")
plt.title("Correlation Heatmap: Day vs No. of Trains", fontsize=14)
# plt.show()


# ---insights and recommenadations on correlation:


#  corr coefficient: 0.38 means there is a
#  low positive realtio n between both the values






# --understanding the data:

# print(trains_per_day_sorted,"\n\n")   #-- starting from monday
# print(pd.DataFrame(trains_per_days))  #-- simply filtering the train acc to days and giving count



# plt.show()