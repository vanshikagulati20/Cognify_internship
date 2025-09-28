--> Railway Data Cleaning and Analysis

Internship Task at Cognify Technologies – Data Engineer Intern


--> Objective of project:
This project was completed as part of my internship at Cognify Technologies as a Data Engineer Intern.
The main goal was to:

Read raw railway data.

Clean and preprocess the dataset.

Create new useful features.

Extract meaningful insights.

Visualize important trends using graphs.




--> All about code:
The folder contains 4 Python files and the raw dataset.

Railway_info.csv → raw railway dataset.

task1.py & task2.py → Data exploration and preprocessing (cleaning, transformations, feature engineering).

task3.py & task4.py → Visualizations and advanced analysis.

Technologies used: Python, Pandas, NumPy, Matplotlib, Seaborn, Plotly.

-> Though the data is more of categorical data but you can see some trends between No. of trains and weekdays , No. of source and destination stations and many more.






--> Key variables for reference:

🔹 Level 1: Data Exploration

railway_data → main DataFrame loaded from Railway_info.csv.

shape → number of rows and columns in the dataset.

stats_data → statistical summary (.describe()).

info → dataset structure and datatypes.

row_having_null → rows with all values missing.

data_types → datatypes of each column.

missing_values → count of missing values per column.

no_of_trains → total unique trains.

source_stations & no_of_source_stations → list & count of unique source stations.

destination_stations & no_of_destination_stations → list & count of unique destination stations.

most_common_source_station → most frequent starting station.

most_common_destiation_station → most frequent ending station.





🔹Level 2: Data Transformation

filter_by_days → count of trains per days column.

Day_Name → cleaned weekday column (e.g., "Monday").

Is_Daily → boolean column for daily trains.

trains_per_days → count of trains per day.

trains_specific_days → grouped trains by Day_Name.

trains_on_Monday, trains_on_Saturday → subset of trains running on specific days.

trains_count_by_days → number of trains for each day.

Train_from_station → trains filtered by a specific station.

group_by_Source_station → train count per source station.

trains_perday_perstation → trains grouped by station & day.

Avg_trains_perday_perstation → average number of trains per station.

Operating_day → new column labeling trains as Weekend or Weekday.



🔹 Level 3: Analysis & Visualization

trains_per_day → total trains per day (unsorted).

trains_per_day_sorted → trains per day in correct order (Mon → Sun).

Source_stations, Destinantion_Stations → count of unique stations.

daily_trains, non_daily_trains → counts of daily vs. non-daily trains.

day_mapping → dictionary mapping weekdays to numbers (Mon=1, …, Sun=7).

df → DataFrame for plotting (Day vs No. of trains).

cor_matrix → correlation between day numbers and train counts.

railway_sample → random sample of 10 trains.

station_counts → frequency of source/destination stations.

top_10_stations → top 10 busiest source/destination stations.


->Some of the visual insights generated include:

Distribution of train journeys across weekdays.

Source vs. destination stations (pie chart).

Daily vs. non-daily trains.

Heatmap showing correlation between weekdays and train frequency.

Top 10 busiest source and destination stations.


--> What you need to run the see the visualization part:
git clone <repo-link>
cd project-folder
pip install -r requirements.txt
python file.py


(You can run task3.py or task4.py to see the graphs — ensure plt.show() is at the end of the script.)



--> This project involved:

Cleaning and preprocessing raw railway data.

Creating new features (Day_Name, Is_Daily, Operating_day).

Identifying key patterns like busiest stations and daily vs. non-daily trains.

Visualizing insights for better understanding of railway operations.

This work demonstrates data cleaning, transformation, and visualization skills applied during my Data Engineer Internship at Cognify Technologies.