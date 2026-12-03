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

from datasets import *

def bar():
  dataset = input("Which dataset will you use for the bar graph?\nOptions: subway, bway, longrunning, bwaydetail, historic\n")

  if dataset == "subway":
    y = input("Enter value for y axis.\nOptions: subway_line_used_most_often, use_of_subway_frequency, get_to_subway_via, survey_stop_location, survey_stop_borough\n")
    color = input("Include overall satisfaction data? yes/no\n")

    if y == "subway_line_used_most_often":
      question = input("What is the most often used subway line? ")
      if question == "1":
        print("Yes! People surveyed in 2019 most often use the 1 line.")
      else:
        print("Nope! The most often used line is the 1.")

    elif y == "get_to_subway_via":
      question = input("What is the most common way to get to the subway? ")
      if question == "Walk" or question == "walk":
        print("Yup! Most people walk to the subway.")
      else:
        print("Incorrect!")

    elif y == "survey_stop_borough":
      question = input("Which borough do you think was the most surveyed?\nType 'Brooklyn', 'Bronx', 'Queens', 'Manhattan', or 'Staten Island'.\n")
      if question == "Brooklyn":
        print("Correct!")
      elif question == "Bronx" or "Queens" or "Manhattan" or "Staten Island":
        print("Incorrect!")
      else:
        question = input("Please type one of the five boroughs.")

    if color == "yes" or color == "Yes":
      sns.displot(subway, y=f"{y}", hue="overall_satisfaction")
    elif color == "no" or color == "No":
      sns.displot(subway, y=f"{y}")

  elif dataset == "bway":
    y = input("Enter a value for the y axis.\nOptions: Playing Weeks, New Productions\n")
    sns.displot(bway, y=f"{y}")

  elif dataset == "longrunning":
    y = input("Enter a value for the y axis.\nOptions: # of Performances, Opening Date, Closing Date\n")
    color = input("Include type data? yes/no\n")

    if color == "yes" or color == "Yes":
      sns.displot(longrunning, y=f"{y}", hue="Show Type")
    elif color == "no" or color == "No":
      sns.displot(longrunning, y=f"{y}")

  elif dataset == "bwaydetail":
    y = input("Enter a value for the y axis.\nOptions: New Musicals, New Plays, Musical Revivals, Play Revivals\n")
    color = input("Include weeks data? yes/no\n")

    if color == "yes" or color == "Yes":
      sns.displot(bwaydetail, y=f"{y}", hue="Weeks in Season")
    elif color == "no" or color == "No":
      sns.displot(bwaydetail, y=f"{y}")

  elif dataset == "historic":
    print("Manhattan has the most historic districts in New York City. Staten Island has the fewest.")
    sns.displot(historic, y="Borough")

def box():
  dataset = input("Which dataset do you want to use for a pie chart?\nOptions: attendance, votes\n")

  if dataset == 'votes':
    x = input("Input a value for the x axis.\nOptions: Year, Geo_Level\n")

    fig = px.box(votes, x=f"{x}", y="Turnout")
    fig.show()

  elif dataset == 'attendance':
    y = input("Input a value for the y axis.\nOptions: # Total Days, # Days Absent, # Days Present, % Attendance, % Chronically Absent\n")

    fig = px.box(attendance, x="Year", y=f"{y}")
    fig.show()

def dline():
  dataset = input("Which dataset do you want to use for the 3D line graph?\nOptions: bwaydetail, bway\n")

  if dataset == "bwaydetail":
    fig = px.line_3d(bwaydetail, x="Season", y="Attendance", z="% Capacity")
    fig.show()

  elif dataset == "bway":
    fig = px.line_3d(bway, x="Season", y="Playing Weeks", z="New Productions")
    fig.update_xaxes(type='category')
    fig.show()

def pie():
  dataset = input("Which dataset do you want to use for a pie chart?\nOptions: mta, subway, signage, parks, longrunning, historic, monuments\n")

  if dataset == 'subway':
    piedata = input("What data do you want to display on the chart? \nOptions: is_subway_affordable, survey_stop_borough, get_to_subway_via, use_of_subway_frequency\n")

    if piedata == "is_subway_affordable":
      title = "Is the subway affordable?"

      question = input("Do you think more people agree or disagree with the subway being affordable?\nType 'agree' or 'disagree'.\n")
      if question == "agree" or question == "Agree":
        print("Correct! 62.9% of people surveyed in 2019 agree that the subway is affordable.")
      elif question == "disagree" or question == "Disagree":
        print("Nope! Only 37.1% of people surveyed in 2019 do not agree that the subway is affordable.")
      else:
        question = input("Please type 'agree' or 'disagree'. ")
        if question == "agree" or question == "Agree":
          print("Correct! 62.9% of people surveyed in 2019 agree that the subway is affordable.")
        else:
          print("Nope! Only 37.1% of people surveyed in 2019 do not agree that the subway is affordable.")

    elif piedata == "survey_stop_borough":
      title = "Survey by borough"

      question = input("Which borough do you think was the most surveyed?\nType 'Brooklyn', 'Bronx', 'Queens', 'Manhattan', or 'Staten Island'.\n")
      if question == "Brooklyn" or question == "brooklyn":
        print("Correct!")
      elif question == "Bronx" or question == "Queens" or question == "Manhattan" or question == "Staten Island":
        print("Incorrect!")
      else:
        question = input("Please type one of the five boroughs. ")

    elif piedata == "get_to_subway_via":
      title = "Method of getting to the subway"

      question = input("What is the most common way to get to the subway?\n")
      if question == "Walk" or question == "Walking" or question == "walk" or question == "walking":
        print("Yup! Most people walk to the subway.")
      else:
        print("Incorrect! Most people walk to the subway.")

    elif piedata == "use_of_subway_frequency":
      title = "Subway use frequency"

    fig = px.pie(subway, names=f"{piedata}", title=f"{title}")
    fig.show()

  elif dataset == 'signage':
    piedata = input("What data do you want to display on the chart? \nOptions: Borough, SignStatus, MountingSurface\n")

    if piedata == 'Borough':
      title = "Parks by Borough"
    elif piedata == 'SignStatus':
      title = "Sign Status"
    elif piedata == "MountingSurface":
      title = "Surface sign is mounted on"

    fig = px.pie(signage, names=f"{piedata}", title=f"{title}")
    fig.show()

  elif dataset == 'parks':
    piedata = input("What data do you want to display on the chart? \nOptions: RECREATION CATEGORY, TYPE CATEGORY, BOROUGH\n")

    if piedata == 'RECREATION CATEGORY':
      title = "Parks by recreation category"
    elif piedata == 'TYPE CATEGORY':
      title = "Parks by type"
    elif piedata == "BOROUGH":
      title = "Parks by borough"

      question = input("Which borough has the most parks?\nType 'Brooklyn', 'Bronx', 'Queens', 'Manhattan', or 'Staten Island'.\n")
      if question == "Brooklyn" or question == "brooklyn":
        print("Yes! Almost 30% of the parks in New York City are in Brooklyn.")
      elif question == "Queens" or question == "queens":
        print("Close. Queens is right behind Brooklyn, with just over a quarter of NYC's parks.")
      elif question == "Bronx" or question == "Manhattan" or question == "Staten Island":
        print("Incorrect!")
      else:
        question = input("Please type one of the five boroughs. ")

    fig = px.pie(parks, names=f"{piedata}", title=f"{title}")
    fig.show()

  elif dataset == 'mta':
    piedata = input("What data do you want to display on the chart? \nOptions: Division, Line, Borough, Structure\n")

    if piedata == 'Division':
      title = "Subway stops by division"
    elif piedata == 'Line':
      title = "Subway stops by line"
    elif piedata == "Borough":
      title = "Subway stops by borough"
    elif piedata == "Structure":
      title = "Subway stops by structure type"

    fig = px.pie(mta, names=f"{piedata}", title=f"{title}")
    fig.show()

  elif dataset == 'longrunning':
    question = input("Do you think there are more long-running plays or musicals?\n")

    if question == "plays" or question == "Plays":
      print("Nope! Only 14% of the top 50 longest running shows are plays.")
    elif question == "musicals" or question == "Musicals":
      print("Yes! 86% of the top 50 longest running shows are musicals.")

    fig = px.pie(longrunning, names="Show Type", title="Long-running Shows by Type")
    fig.show()

  elif dataset == 'historic':
    question = input("Which borough has the most historic districts?\nType 'Brooklyn', 'Bronx', 'Queens', 'Manhattan', or 'Staten Island'.\n")
    if question == "Manhattan" or question == "manhattan":
      print("Yes! Manhattan has the most historic districts, with nearly half of them!")
    elif question == "Staten Island" or question == "staten island" or question == "Staten island":
      print("Nope! Staten Island has the least amount of historic districts.")
    else:
      print("Nope! Manhattan has the most historic districts in NYC.")

    fig = px.pie(historic, names="Borough", title="Historic Districts by Borough")
    fig.show()

  elif dataset == 'monuments':
    piedata = input("What data do you want to display?\nOptions: borough, commboard\n")

    fig = px.pie(monuments, names=f"{piedata}", title=f"Monuments by {piedata}")
    fig.show()

def line():
  dataset = input("Which dataset do you want to use for the line graph?\nOptions: bway, bwaydetail\n")

  if dataset == "bway":
    y = input("Input a value for the y axis.\nOptions: Gross (by millions), Attendance (by millions), Playing Weeks, New Productions\n")

    fig = px.line(bway, x='Season', y=f"{y}")
    fig.update_xaxes(type='category')
    fig.show()

  elif dataset == "bwaydetail":
    y = input("Input a value for the y axis.\nOptions: Attendance, % Capacity, Avg Admission, Total New Productions, Weeks in Season\n")

    fig = px.line(bwaydetail, x='Season', y=f"{y}")
    fig.show()

def dscatter():
  dataset = input("Pick a dataset for the 3D scatter plot.\nOptions: parks, mta, subway, longrunning\n")

  if dataset == "parks":
    x = input("Input a value for the x axis.\nOptions: BOROUGH, TYPE CATEGORY\n")
    color = input("Input a value for the color key.\nOptions: BOROUGH, TYPE CATEGORY, RECREATION CATEGORY\n")

    fig = px.scatter_3d(parks, x=f"{x}", y='ACTIVE PERCENT', z='ACTIVE ACRES',
                  color=f"{color}")
    fig.show()

  elif dataset == "mta":
    x = input("Input a value for the x axis.\nOptions: Borough, Line\n")
    color = input("Input a value for the color key.\nOptions: Structure, Line, Division\n")

    fig = px.scatter_3d(mta, x=f"{x}", y='North Direction Label', z='South Direction Label',
                  color=f"{color}")
    fig.show()

  elif dataset == "subway":
    x = input("Input a value for the x axis.\nOptions: get_to_subway_via, primary_use_of_subway\n")
    color = input("Input a value for the color key.\nOptions: overall_satisfaction, is_subway_affordable, opinion_on_increased_fares, survey_stop_borough\n")

    fig = px.scatter_3d(subway, x=f"{x}", y='subway_line_used_most_often', z='use_of_subway_frequency',
                  color=f"{color}")
    fig.show()

  elif dataset == "longrunning":
    fig = px.scatter_3d(longrunning, x="Opening Date", y='Closing Date', z='# of Performances', color="Show Type")
    fig.show()

def heatmap():
  dataset = input("Which dataset do you want to use for the heatmap?\nOptions: parks, bway, bwaydetail\n")
  marg = input("How would you like to display data in the margins? Type 'histogram' or 'box'.\n")

  if dataset == "parks":
    fig = px.density_heatmap(parks, x="BOROUGH", y="ACTIVE PERCENT", marginal_x=f"{marg}", marginal_y=f"{marg}")
    fig.show()

  if dataset == "bway":
    fig = px.density_heatmap(bway, x="Season", y="Attendance (by millions)", marginal_x=f"{marg}", marginal_y=f"{marg}")
    fig.update_xaxes(type='category')
    fig.show()

  if dataset == "bwaydetail":
    y = input("Input a value for the y axis.\nOptions: New Musicals, Musical Revivals, New Plays, Play Revivals\n")

    fig = px.density_heatmap(bwaydetail, x="Season", y=f"{y}", marginal_x=f"{marg}", marginal_y=f"{marg}")
    fig.update_xaxes(type='category')
    fig.show()

def hist():
  dataset = input("Which dataset do you want to use for a histogram?\nOptions: bway, mta, subway, signage\n")

  if dataset == 'mta':
    x = input("Input a value for the x axis.\nOptions: Division, Line, Borough, Structure, North Direction Label, South Direction Label\n")
    color = input("Input a value for the color key.\nOptions: Division, Line, Borough, Structure, North Direction Label, South Direction Label\n")

    fig = px.histogram(mta, x=f"{x}", color=f"{color}")
    fig.update_layout(bargap=0.2)
    fig.show()

  elif dataset == 'subway':
    x = input("Input a value for the x axis.\nOptions: subway_line_used_most_often, get_to_subway_via, primary_use_of_subway, is_subway_affordable, survey_stop_borough, overall_satisfaction\n")
    color = input("Input a value for the color key.\nOptions: subway_line_used_most_often, get_to_subway_via, primary_use_of_subway, is_subway_affordable, survey_stop_borough, overall_satisfaction\n")

    fig = px.histogram(subway, x=f"{x}", color=f"{color}")
    fig.update_layout(bargap=0.2)
    fig.show()

  elif dataset == 'bway':
    x = input("Input a value for the x axis.\nOptions: Gross (by millions), Attendance (by millions), Playing Weeks, New Productions\n")

    fig = px.histogram(bway, x=f"{x}")
    fig.update_layout(bargap=0.2)
    fig.update_xaxes(type='category')
    fig.show()

  elif dataset == 'signage':
    x = input("Input a value for the x axis.\nOptions: Borough, MountingSurface\n")
    color = input("Input a value for the color key.\nOptions: AmenityType, Borough, SignStatus\n")

    fig = px.histogram(signage, x=f"{x}", color=f"{color}")
    fig.update_layout(bargap=0.2)
    fig.show()

def scatter():
  dataset = input("Which dataset do you want to use for a scatter plot?\nOptions: bway, votes, parks\n")

  if dataset == 'bway':
    print("Options: Season, Gross (by millions), Attendance (by millions), Playing Weeks, New Productions")
    x = input("Input a value for the x axis. ")
    y = input("Input a value for the y axis. ")

    print("Options: Playing Weeks, New Productions")
    size = input("Input a value for the point size. ")

    fig = px.scatter(bway, x=f"{x}", y=f"{y}", size=f"{size}")
    fig.update_xaxes(type='category')
    fig.update_yaxes(type='category')
    fig.show()

  elif dataset == 'votes':
    x = input("Input a value for the x axis.\nOptions: Election, Year\n")
    y = input("Input a value for the y axis.\nOptions: Voted, Did_Not_Vote, Turnout\n")
    color = input("Input a value for the color key.\nOptions: Geo_Level, Election\n")

    fig = px.scatter(votes, x=f"{x}", y=f"{y}", color=f"{color}")
    fig.show()

  elif dataset == 'parks':
    x = input("Input a value for the x axis.\nOptions: RECREATION CATEGORY, TYPE CATEGORY, BOROUGH\n")
    y = input("Input a value for the y axis.\nOptions: OPEN SPACE ACRES, ACTIVE PERCENT, PASSIVE PERCENT,\n")

    fig = px.scatter(parks, x=f"{x}", y=f"{y}")
    fig.show()
