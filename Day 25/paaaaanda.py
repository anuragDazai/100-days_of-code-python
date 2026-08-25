# This is a method but it takes heavy labour and  time to complete the task.
# with open("Day 25/weather_data.csv", "r") as file:
#     print(file.readlines())

# this way is also soo much hassle to do a simple task, what if the data is wayyyyy biggggg.....

# import csv #python has inbuild module for reading and writing data from .csv files
# with open("Day 25/weather_data.csv", "r") as file:
#     contents = csv.reader(file) #contents is a list of lists , every inner list represents 1 row of .csv file (1 weather record)
#     tempreature = []
#     for rows in contents:
#         tempreature.append(rows[1])
#     print(tempreature)
    
import pandas

data = pandas.read_csv("Day 25/weather_data.csv")
print(data)
print(data["temp"])



import pandas as pd

newData = pd.DataFrame({
    "temp": [25, 26, 27],
    "humidity": [80, 85, 82]
})

print(newData)
