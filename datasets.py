# Import libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import xarray as xr
import plotly.express as px
import plotly.graph_objects as go
from ipywidgets import interact, interactive, fixed, interact_manual
import ipywidgets as widgets

# Mount drive
from google.colab import drive
drive.mount('/content/drive')

# Import datasets
bway = pd.read_csv('/content/drive/MyDrive/coding/Final Project/CSVs/Broadway shows from the 1980-81 season to the present - Sheet1.csv')
mta = pd.read_csv('/content/drive/MyDrive/coding/Final Project/CSVs/MTA_Subway_Stations_20261128.csv')
subway = pd.read_csv('/content/drive/MyDrive/coding/Final Project/CSVs/Subway_Rider_Survey_(2019)_20261121.csv')
votes = pd.read_csv('/content/drive/MyDrive/coding/Final Project/CSVs/Historical_Voter_Turnout_20261130.csv')
signage = pd.read_csv('/content/drive/MyDrive/coding/Final Project/CSVs/Parks_Signs_20261130.csv')
attendance = pd.read_csv('/content/drive/MyDrive/coding/Final Project/CSVs/Attendance_Results_2013-2019_20261130.csv')
parks = pd.read_csv('/content/drive/MyDrive/coding/Final Project/CSVs/NYC_Parks_Active_and_Passive_Recreation_20261130.csv')
bwaydetail = pd.read_csv('/content/drive/MyDrive/coding/Final Project/CSVs/BroadwayInDetail-2020to2026-v2 - Sheet1.csv')
longrunning = pd.read_csv('/content/drive/MyDrive/coding/Final Project/CSVs/LongestRunningShows - Sheet1.csv')
historic = pd.read_csv('/content/drive/MyDrive/coding/Final Project/CSVs/Historic_Districts_20261202.csv')
monuments = pd.read_csv('/content/drive/MyDrive/coding/Final Project/CSVs/NYC_Parks_Monuments_20261202.csv')

# Ensure 'Season' is treated as a categorical string sorted chronologically
bway['Season'] = bway['Season'].astype(str)
bway = bway.sort_values('Season', ascending=True).reset_index(drop=True)

# Check range
print("Bway season range:", bway['Season'].min(), "to", bway['Season'].max())

# Clean and convert Gross and Attendance columns to numeric types
bway['Gross (by millions)'] = (
    bway['Gross (by millions)']
    .astype(str)
    .str.replace('$', '', regex=False)
    .str.replace(',', '', regex=False)
    .astype(float)
)

bway['Attendance (by millions)'] = pd.to_numeric(bway['Attendance (by millions)'], errors='coerce')

# Clean and convert 'Playing Weeks' and 'New Productions' to numeric integers
bway['Playing Weeks'] = (
    bway['Playing Weeks']
    .astype(str)
    .str.replace(',', '', regex=False)
    .astype(float)
)

bway['New Productions'] = pd.to_numeric(bway['New Productions'], errors='coerce')

# Confirm the data types
print(bway[['Season', 'Gross (by millions)', 'Attendance (by millions)', 'Playing Weeks', 'New Productions']].dtypes)
display(bway.head())
