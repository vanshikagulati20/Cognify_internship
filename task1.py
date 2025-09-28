import pandas as pd

# ------------ Level 1: Data Exploration and Basic Operations --------------


# Task 1.1

#-- Loading the dataset 
railway_data=pd.read_csv("Railway_info.csv")

# --displaying first 10 rows
# print(railway_data.head(10))

# --Basic strcuture of Data
shape=railway_data.shape
stats_data=railway_data.describe
info=railway_data.info()
row_having_null=railway_data[railway_data.isnull().all(axis=1)]  #-There is no null row in whole dataset

# --getting the datatype of each column
data_types=railway_data.dtypes

# --Checking for missing values in wholedataset column wise
missing_values=railway_data.isnull().sum()










# Task 1.2

# --No. of trains
no_of_trains=railway_data["Train_Name"].nunique()

# --unique source stations
source_stations=railway_data["Source_Station_Name"].unique()  
no_of_source_stations=railway_data["Source_Station_Name"].nunique()

# --unique destination stations
destination_stations=railway_data["Destination_Station_Name"].unique()
no_of_destination_stations=railway_data["Destination_Station_Name"].nunique()

# --Most common source and destination stations

most_common_source_station=railway_data["Source_Station_Name"].mode()[0]
most_common_destiation_station=railway_data["Destination_Station_Name"].mode()[0]










# Task 1.3

# --No missing values in dataset
missing_value=railway_data.isnull().sum()

# --But if there is any null value
railway_data.fillna("UNKNOWN",inplace=True)

# --Standardize the format of station names
railway_data['Source_Station_Name']=railway_data['Source_Station_Name'].str.upper()
railway_data['Source_Station_Name']=railway_data['Source_Station_Name'].str.strip()

railway_data['Destination_Station_Name'] = railway_data['Destination_Station_Name'].str.strip()
railway_data['Destination_Station_Name'] = railway_data['Destination_Station_Name'].str.upper()

# --we can expand abbrevations for user convinience too!
abb_station={
    "NDLS": "NEW DELHI",
    "CST": "CHHATRAPATI SHIVAJI TERMINUS",
    "BCT": "MUMBAI CENTRAL"
}
railway_data['Source_Station_Name']=railway_data['Source_Station_Name'].replace(abb_station)
railway_data['Destination_Station_Name']=railway_data['Destination_Station_Name'].replace(abb_station)
