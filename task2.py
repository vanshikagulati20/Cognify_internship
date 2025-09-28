import pandas as pd
import numpy as np

#----------- Level 2: Data Transformation and Aggregation-------------


# Task 2.1


railway_data=pd.read_csv("Railway_info.csv")

# trains on specific days
filter_by_days=railway_data.groupby('days').size()
# print(filter_by_day)

# Through above filtering we came to Know that 'days' column contains 2 
# different categories: 'Monday' & 'Mondayd'
# The conclusion says that 'Mondayd' means 'that trains run daily so on monday too'

# Lets create Two seperate columns: Day_Name and Is_Daily
railway_data['Day_Name']= railway_data['days'].str.replace("d$","",regex=True)
railway_data['Is_Daily']= railway_data["days"].str.endswith("d")

trains_per_days=railway_data.groupby('Day_Name')['Train_Name'].size()


# --filter to show trains on specific day:
trains_specific_days=railway_data.groupby('Day_Name')['Train_Name']

trains_on_Monday=trains_specific_days.get_group("Monday")
trains_on_Saturday=trains_specific_days.get_group("Saturday")

# count of trains on each day:
trains_count_by_days=railway_data.groupby('Day_Name')['Train_Name'].size()


# Creating new dataFrame for trains That start from s specific station
Specific_Station="Yamuna Bridge"
# filter rows
Train_from_station=railway_data[railway_data["Source_Station_Name"]==Specific_Station.upper()]

# creating a copy
Trains_from_station_df=Train_from_station.copy()




# Task 2.2

group_by_Source_station=railway_data.groupby("Source_Station_Name")["Source_Station_Name"].size()

trains_perday_perstation=railway_data.groupby(["Source_Station_Name","Day_Name"]).size()

Avg_trains_perday_perstation=trains_perday_perstation.groupby("Source_Station_Name").mean()

# print(Avg_trains_perday_perstation)






# Task 2.3



condition=railway_data['Day_Name'].isin(['Saturday', 'Sunday'])
railway_data["Operating_day"]=np.where(condition,'Weekend','Weekday')

# print(railway_data[["Day_Name","Operating_day"]])










