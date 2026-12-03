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

# Import functions and datasets
from functions import *
from datasets import *
from requirements import *

# Import functions as functions
import functions

functions.subway = subway
functions.mta = mta
functions.parks = parks
functions.signage = signage
functions.historic = historic
functions.monuments = monuments
functions.bway = bway
functions.bwaydetail = bwaydetail
functions.longrunning = longrunning
functions.attendance = attendance
functions.votes = votes

# Data viz creation
def data_viz_create():
  dataviz = input("What kind of data visualization would you like to create?\nOptions: Bar, Box, Heatmap, Histogram, Line, 3D Line, Pie, Scatter, 3D Scatter\n")
  
  if dataviz == "Bar":
    bar()
  elif dataviz == "Box":
    box()
  elif dataviz == "3D Line":
    dline()
  elif dataviz == "Pie":
    pie()
  elif dataviz == "Line":
    line()
  elif dataviz == "3D Scatter":
    dscatter()
  elif dataviz == "Heatmap":
    heatmap()
  elif dataviz == "Histogram":
    hist()
  elif dataviz == "Scatter":
    scatter()
