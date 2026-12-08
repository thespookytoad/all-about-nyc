# Data Visualization
This file includes functions that read datasets and create data visualizations based on user input. Below are short descriptions of each dataset and a link to the Colab notebook so you can try it yourself!

# The Datasets
**Transportation**
* mta: Subway stops by line, division, structure type, borough, and stop label.
* subway: Subway rider survey, including lines often used, frequency of use, satisfaction, and boroughs.

**Parks**
* parks: New York City parks by percentage of park that is active vs passive, type of park, borough.
* signage: New York City parks by borough, sign status, park type, sign mounting surface.
* historic: Historic districts in New York City designated by the Landmarks Preservation Commission.
* monuments: List of permanent public monuments that are maintained by NYC Parks.

**Theater**
* bway: Broadway seasons from 1980 to 2026 by grosses, attendance numbers, playing weeks, and new productions.
* bwaydetail: A more in-depth look at the 2020 to 2026 Broadway seasons. Includes playing weeks, attendance, grosses, admission costs, and productions by type.
* longrunning: The top 50 longest running shows on Broadway.

**Other**
* votes: Voter turnout by geo level, election, and year. Includes amount of people who voted, didn't vote, and were not eligible to vote.
* attendance: New York City school attendance by borough, district, school, grade, and demographic. Includes total days, days present, days absent, and attendance percentage.

**Sources**

All datasets are from the NYC Open Data catalog and the Broadway League.

https://data.cityofnewyork.us/browse?q=&sortBy=newest&utf8=&pageSize=20&page=1

https://www.broadwayleague.com/research/statistics-broadway-nyc/

# Visualizations
* Bar graph
* Box plot
* Heatmap
* Histogram
* Line graph
* 3D line graph
* Pie chart
* Scatter plot
* 3D scatter plot

# Colab Notebook
Copy this code into a Colab Notebook:

```python
!git clone https://github.com/thespookytoad/all-about-nyc
%cd all-about-nyc
!pip install -r requirements.txt
from project import *
data_viz_create()
```

Or click the link!

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/thespookytoad/all-about-nyc/blob/main/AllAboutNYC_GitHub.ipynb)

# CSV Files
I ran into some issues trying to make the CSV files available when this is shared. So, for now, if you download them (via one of the links below) to your drive and save them into folders matching the paths in datasets.py, it will work! (I spent a few hours trying to fix this and eventually needed to move on. Will come back to it in the future!)

ZIP file: https://drive.google.com/file/d/1-5zRw3--aCA08wGPY6hJ5y-AFmHT4Sug/view?usp=sharing

Github link: https://github.com/thespookytoad/nyc_csv_files

Save datasets in file path: MyDrive → coding → Final Project → CSVs

# Presentation
Google slideshow including more information on this project: https://docs.google.com/presentation/d/1OODrlgu_HzkWevT60RsfTZcyt1nzv7eDooRGhsmgLBQ/edit?usp=sharing
